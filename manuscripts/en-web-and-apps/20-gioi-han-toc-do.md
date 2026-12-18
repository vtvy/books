A note-taking app lets users sign in with a code sent by email. A buggy script keeps pressing "send code" and fills the user's inbox. A rate limit sets how many requests each account may send in a period of time. It must also tell the client when it may try again. This chapter uses a token bucket, a method that allows a small burst of requests while keeping the correct average rate.

## A lazily computed token bucket

The bucket holds at most 4 tokens. Tokens refill at 0.5 tokens per second, that is, one token every two seconds. Each request takes one token. When there are no tokens, the request is rejected. Instead of running a background counter, the code works out how many tokens to add only when a request arrives.

```js
class TokenBucket {
  constructor(capacity, perSecond) {
    this.capacity = capacity;
    this.rate = perSecond;
    this.tokens = capacity;
    this.last = 0;
  }
  take(now) {
    const refill = (now - this.last) * this.rate;
    this.tokens = Math.min(this.capacity, this.tokens + refill);
    this.last = now;
    if (this.tokens >= 1) {
      this.tokens -= 1;
      return { ok: true };
    }
    return { ok: false, retryAfter: Math.ceil((1 - this.tokens) / this.rate) };
  }
}
```

`now` is in seconds, taken from the server's monotonic clock. The system clock can be set backwards. Six requests at second 0 give four successes and two rejections. At second 3, the bucket has 1.5 tokens, so it lets one request through and 0.5 remain. At second 4, the bucket has exactly 1 token, and one request arrives and takes it, leaving 0. Two requests at second 5 see 0.5 tokens, so both are rejected, each with a wait time of one second.

## Responding with HTTP

When you reject, return status 429 Too Many Requests with a `Retry-After` header in seconds. The client reads the header and waits; it does not retry immediately. [MDN on status 429](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/429) Choose the limit key by what you need to protect. For example, sending sign-in codes uses a key per email address, while a read API uses a key per account. Log the number of rejections per key to detect both abuse and limits set too tight.

### Exercise W20-E1 · A long pause, then a burst

Start with a full bucket. Four requests at second 0 use up all the tokens. At second 10, five requests arrive back to back. How many succeed?

<details>
<summary>Solution W20-E1</summary>

Ten seconds refill 5 tokens, but the bucket holds only 4. The first four requests succeed. The fifth is rejected with `Retry-After: 2`. Capacity limits the burst size; the refill rate limits the average number of requests.

</details>

### Exercise W20-E2 · Three servers

The app runs three instances behind a load balancer. Each instance keeps its own in-memory bucket with the parameters above. How large a burst can one account really send?

<details>
<summary>Solution W20-E2</summary>

Up to 12 if requests are spread evenly across the three instances. The average rate also triples. You can store the bucket state in a shared store and update it with an atomic operation, or divide the parameters by the number of instances and accept some error when the load balancer distributes unevenly.

</details>

### Exercise W20-E3 · Count rejected requests too?

Someone proposes taking a token even when a request is rejected, to penalise clients that send too fast. What is the effect?

<details>
<summary>Solution W20-E3</summary>

A client that keeps retrying will hold the bucket at or below zero and never be served. This behaviour may suit a password guesser, but it makes life hard for users with a buggy app. If you choose this approach, set a lower bound on the token count and document it clearly in the API documentation.

</details>
