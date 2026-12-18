The AI Index 2025 concludes that complex reasoning is still a challenge: models can solve Mathematical Olympiad problems but still stumble on planning tasks such as PlanBench, even when a correct solution is certain to exist. This chapter works out by hand why planning is hard, reads the numbers for reasoning models on PlanBench, and compares them with a classical planner. [PlanBench paper](https://arxiv.org/abs/2206.10498)

## Blocksworld

The classic problem is Blocksworld: a few named blocks lie on a table, arranged in stacks. Each step may only lift one block from the top of a stack and put it on the table or on top of another stack. The task is to find a sequence of steps that goes from the starting state to the goal state. The number of states grows very fast: 3 blocks have 13 states, 5 blocks have 501, and 10 blocks have nearly 59 million. A classical planner searches this space systematically and guarantees that a plan is correct if it finds one.

![A line of the number of Blocksworld states against the number of blocks, from 1 to 10, on a log scale: 13 states with 3 blocks, 501 with 5 blocks, 58,941,091 with 10 blocks. The line “2ⁿ, for comparison” grows much more slowly.](hinh/t49-the-gioi-khoi.svg)

## Reasoning models on PlanBench

In 2024, Valmeekam et al. tested OpenAI’s o1-preview model on 600 Blocksworld problems. It solved 587 of them correctly, or 97.8%, a big step forward from earlier models. But when the names of the blocks and actions were changed to meaningless words, a version called Mystery Blocksworld, the rate dropped to only 52.8%, even though the logic stayed the same. On 110 problems that need at least 20 steps, the rate was 23.63%. Meanwhile, the classical planner Fast Downward solved 100% of every set, taking 0.265 seconds per problem on average, compared with 40.43 seconds for o1-preview on ordinary Blocksworld. [LLMs Still Can’t Plan; Can LRMs? paper](https://arxiv.org/abs/2409.13373)

This result fits with T38: a model does better when it is allowed to think for longer, but it has no guarantee of being right the way an algorithm does. One practical approach is to combine the two: a language model understands the request and proposes a plan, and a checker or a classical planner checks the plan or finds one, much like the role of the checker in T27 and T46.

### Exercise T49-E1 · Counting the states of 3 blocks

With 3 blocks A, B and C, count the states by the number of stacks: all three in one stack, two stacks, and three separate stacks. Check that the total is 13.

<details>
<summary>Solution T49-E1</summary>

One stack of three blocks: the order from bottom to top can be chosen in 3! = 6 ways. Two stacks, one of 2 blocks and one of 1 block: there are 3 ways to choose the block that stands alone, and the other two blocks can go in 2 orders, so 6 ways. Three separate stacks: 1 way. Total 6 + 6 + 1 = 13.

</details>

### Exercise T49-E2 · Reading the numbers

Calculate how many problems o1-preview solved correctly on Mystery Blocksworld and on the set of 110 long problems. How many times faster is Fast Downward on ordinary Blocksworld?

<details>
<summary>Solution T49-E2</summary>

Mystery Blocksworld: 0.528 × 600 ≈ 317 problems. The long set: 0.2363 × 110 ≈ 26 problems. Speed: 40.43 / 0.265 ≈ 153 times. The reasoning model is slower, costs more, and does not guarantee a correct answer. Its advantage is that it takes requests in natural language, so no one needs to rewrite the problem in a formal language.

</details>

### Exercise T49-E3 · Why renaming lowers the score

The logic of Mystery Blocksworld is exactly the same as ordinary Blocksworld; only the names change. The score falls from 97.8% to 52.8%. What does this suggest about how the model solves the problems? Relate it to T35.

<details>
<summary>Solution T49-E3</summary>

If the model reasoned purely by the rules, renaming would not change the score. The sharp fall suggests that part of its success comes from recognizing a familiar problem, one that appears often in the training data, and not only from abstract reasoning. This is why T35 recommends using new or modified questions for evaluation: a score on familiar questions can overestimate real ability.

</details>
