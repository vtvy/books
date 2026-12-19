T38 asks what transformers cannot compute. This chapter asks the opposite: for what they can compute, how compactly do they describe it? Bergsträßer, Cotterell and Lin proved that transformers are far more compact than classical descriptions, and that this very compactness makes verifying transformers provably hard. This is the other of the two Outstanding Papers of ICLR 2026, alongside the multi-turn conversation paper of T76. [Transformers are Inherently Succinct paper](https://arxiv.org/abs/2510.19315)

## A binary counter

Example 2 in the paper uses N = 4 bits. A valid string looks like 0000a#0001b#0010a#…#1111c#: the 4-bit numbers from 0 to 15 in order, each followed by a letter, separated by #, and every two neighbouring letters must belong to a list of allowed pairs. To check the counter, each # position uses attention to pick the nearest # to its left, then compares the two bit strings just before them: the later one must equal the earlier one plus 1. This comparison can be written with an expression of size only about N²: for each bit position k, check that the bits before k flip from 1 to 0, bit k flips from 0 to 1, and the bits after k stay the same. But the shortest accepted string must pass through all 2^N numbers, so it has (N + 2) × 2^N symbols: 96 symbols when N = 4. A finite automaton with q states, if it accepts any string at all, accepts one shorter than q, because a longer string must pass through some state twice and the loop in between can be cut out. So the automaton needs at least (N + 2) × 2^N states, while the transformer grows only polynomially in N.

![Log-scale plot for N from 1 to 6: the transformer grows about like N², the automaton needs at least (N + 2) × 2^N states, and with the many-row construction, the automaton size reaches the order of 2^(2^N).](hinh/t77-transformer-gon.svg)

## Compact means hard to check

By stacking many such strings into rows and adding constraints between rows, the authors build polynomial-size transformers whose shortest accepted string has length of the order of 2^(2^N). As a result, for fixed-precision transformers, the smallest equivalent description in linear temporal logic or as a recurrent network, and by extension as a state space model of T26, can be exponentially large, while as a finite automaton it can be doubly exponentially large. The consequence: basic verification questions, such as whether a transformer accepts any string at all, or whether two transformers are equivalent, are EXPSPACE-complete. Under standard complexity-theoretic assumptions, no algorithm can solve them in less than doubly exponential time. The result is proved for hard-attention transformers with fixed precision, an abstract model widely used to analyse real transformers. But it shows why the hope of formally verifying a model, as in T33 and T45, meets a limit already in theory.

```mermaid
%% alt: The chain of reasoning in the paper. A polynomial-size transformer describes a language. An equivalent description in linear temporal logic or as a recurrent network may need exponential size, and as a finite automaton doubly exponential size. Because it is so compact, checking whether a transformer accepts any string at all is EXPSPACE-complete.
flowchart TD
  T[Polynomial-size transformer] --> L[Linear temporal logic, recurrent network:<br>may need exponential size]
  T --> A[Finite automaton:<br>may need doubly exponential size]
  L --> V[So compact that it is hard to check]
  A --> V
  V ==> E[Checking whether it accepts any string:<br>EXPSPACE-complete]
```

### Exercise T77-E1 · Length of the shortest string

With N = 4, write the first three blocks of a valid string. How many symbols long is each block? Check that the whole string has 96 symbols. How long is it with N = 10?

<details>
<summary>Solution T77-E1</summary>

The first three blocks: 0000a#, 0001b#, 0010a#, with letters chosen so that every neighbouring pair is allowed. Each block has N bits, one letter and one #, that is N + 2 = 6 symbols. There are 2^4 = 16 blocks, so the length is 16 × 6 = 96 symbols. With N = 10: 2^10 × 12 = 1,024 × 12 = 12,288 symbols.

</details>

### Exercise T77-E2 · How many states an automaton needs

Using the loop-cutting argument, show that an automaton accepting exactly this language with N = 4 must have at least 96 states. With N = 30, how many states does the automaton need at least? How does the attention comparison grow?

<details>
<summary>Solution T77-E2</summary>

If the automaton has q ≤ 95 states, then reading the 96-symbol string it passes through 97 states including the start, so some state repeats. Cutting out the part between the two visits gives a shorter string that is still accepted, contradicting that 96 is the shortest length. So q ≥ 96. With N = 30: (30 + 2) × 2^30 ≈ 3.4 × 10^10 states, about 34 billion. The attention comparison needs only N cases, each checking N bits, so it grows about like N²: about 900 instead of 34 billion.

</details>

### Exercise T77-E3 · Doubly exponential

Compute 2^(2^N) for N = 5 and N = 6. If a verification algorithm needed that many steps and ran 10^9 steps per second, how long would it take with N = 6? Why does this result not mean that every real transformer is impossible to verify?

<details>
<summary>Solution T77-E3</summary>

2^32 ≈ 4.3 × 10^9 and 2^64 ≈ 1.8 × 10^19. With N = 6: 1.8 × 10^19 / 10^9 = 1.8 × 10^10 seconds, divided by about 3.15 × 10^7 seconds per year, gives about 570 years. But EXPSPACE-complete is a worst-case limit: there exist transformers this hard to check, not that every transformer is. The model in the paper is also an abstract one. The result shows that no verification tool can be both general and fast for every transformer, so practical methods must rely on the particular structure of each model.

</details>
