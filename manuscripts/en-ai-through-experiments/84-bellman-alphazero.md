T18, T27 and T51 use reinforcement learning to train language models, but the book has not yet covered its foundations: the value of a state, the Bellman equation, Q-learning from experience, and how AlphaZero combines a neural network with tree search. In 2017, AlphaZero, starting from random moves and knowing only the rules, reached superhuman play within 24 hours in chess, shogi and Go. This chapter works through these ideas by hand. [AlphaZero paper](https://arxiv.org/abs/1712.01815)

## Value and the Bellman equation

An agent in state s chooses action a, receives reward r, and moves to state s′. The value V(s) is the sum of future rewards, each step further away multiplied by a discount factor γ, for example 0.9. The Bellman equation says the optimal value satisfies V(s) = max over a of [r(s, a) + γ × V(s′)]: the value now equals the immediate reward plus the discounted value of where you go next. On a five-cell corridor with the goal to the right of cell 5, stepping into the goal earns 1 and every other step earns 0, so V(cell 5) = 1, V(cell 4) = 0.9, V(cell 3) = 0.81, and so on going back. When the transition rules are not known in advance, Q-learning learns directly from experience: after each step, update Q(s, a) ← Q(s, a) + α × [r + γ × max Q(s′, ·) − Q(s, a)], where α is the learning rate. The quantity in square brackets is the temporal-difference error, the same idea as the advantage that GRPO in T51 uses to update the model.

![Values of five cells along a corridor, with reward 1 for stepping into the goal and discount 0.9: cell 5 is 1, cell 4 is 0.9, cell 3 is 0.81, cell 2 is 0.729, cell 1 is 0.656.](hinh/t84-bellman-alphazero.svg)

## AlphaZero: a neural network guides the search

Chess has far too many positions to compute them all, so search must be selective. AlphaZero uses a neural network that takes a position and returns two things: a probability for each move, and an estimated value of the position. Monte Carlo tree search uses those probabilities to favour promising moves and uses the value instead of playing to the end; when playing against itself for training, each move uses 800 simulations. The search result is a better target for the network to learn from, and the self-play game supplies the win or loss to learn values. AlphaZero examines only 80 thousand positions per second in chess and 40 thousand in shogi, against 70 million for Stockfish and 35 million for Elmo, yet still wins convincingly: the neural network lets it focus on the few variations worth examining. This is also the idea behind thinking longer at run time in T46. Bringing this kind of tree search to language models is harder, because each step has tens of thousands of tokens to choose from and the reward often comes only at the end, and it remains an active research direction.

```mermaid
%% alt: Reinforcement learning from its foundations to AlphaZero. The Bellman equation says value equals the immediate reward plus the discounted value of the next state. Q-learning updates values from experience using the temporal-difference error. AlphaZero uses a neural network to give move probabilities and a value, which guide Monte Carlo tree search, then learns again from the search results and from the wins and losses of self-play.
flowchart TD
  B[Bellman: V = r + γ × next V] --> Q[Q-learning from experience:<br>temporal-difference error]
  B --> N[Neural network gives:<br>move probabilities and value]
  N ==> M[Monte Carlo tree search:<br>800 simulations per move]
  M --> S[Self-play: learn from the search result<br>and from wins and losses]
  S ==> N
```

### Exercise T84-E1 · Value spreads back

On the five-cell corridor, stepping into the goal to the right of cell 5 earns 1, every other step earns 0, and γ = 0.9. Use V(s) = r + γ × V(s′) to compute the values of the five cells. If γ = 0.5, what is V(cell 1)? What does a small γ say about the agent?

<details>
<summary>Solution T84-E1</summary>

V(cell 5) = 1. V(cell 4) = 0 + 0.9 × 1 = 0.9. V(cell 3) = 0.9 × 0.9 = 0.81. V(cell 2) = 0.729. V(cell 1) = 0.9⁴ ≈ 0.656. With γ = 0.5: V(cell 1) = 0.5⁴ = 0.0625. A small γ makes the agent short-sighted: a reward only four steps away is worth almost nothing, so it struggles to learn tasks that take many steps to pay off.

</details>

### Exercise T84-E2 · One Q-learning step

Q(s, a) starts at 0. The agent takes a, receives r = 0, and moves to s′ where max Q(s′, ·) = 0.8. With α = 0.5 and γ = 0.9, compute Q(s, a) after the first update. If the agent repeats exactly this step and max Q(s′, ·) is still 0.8, compute the second. Where does Q(s, a) head?

<details>
<summary>Solution T84-E2</summary>

The target is r + γ × 0.8 = 0 + 0.72 = 0.72. First: Q = 0 + 0.5 × (0.72 − 0) = 0.36. Second: Q = 0.36 + 0.5 × (0.72 − 0.36) = 0.54. Each time, the distance to 0.72 halves: 0.72, 0.36, 0.18, ... so Q heads to 0.72, exactly the Bellman value. Q-learning does not need to know the transition rules, only experience.

</details>

### Exercise T84-E3 · Selective search

Stockfish examines 70 million positions per second, AlphaZero 80 thousand. What is the ratio? In chess, each position has about 35 legal moves. Compute 35³, 35⁴ and 35⁵. In one second, to what depth can each program examine every variation?

<details>
<summary>Solution T84-E3</summary>

70,000,000 / 80,000 = 875 times. 35³ = 42,875, 35⁴ = 1,500,625, 35⁵ = 52,521,875. In one second, AlphaZero can only examine everything to depth 3, and Stockfish to depth 5. In fact both search much deeper by pruning: Stockfish prunes with alpha-beta pruning and hand-written rules, while AlphaZero prunes with its neural network’s move probabilities, so even examining 875 times fewer positions it goes deep into the moves worth examining.

</details>
