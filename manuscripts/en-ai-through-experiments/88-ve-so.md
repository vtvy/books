T24 and T25 make models cheaper with experts and quantization. Another way is pruning: removing weights. After training, over 90% of the weights can be removed without losing accuracy, but training that sparse network from the start usually learns worse. In 2018, Frankle and Carbin offered a surprising explanation: a large network already contains subnetworks that have won the lottery. This chapter works out by hand how to find them, then looks at how far the idea goes with language models. [The Lottery Ticket Hypothesis paper](https://arxiv.org/abs/1803.03635)

## Finding winning tickets

The lottery ticket hypothesis says: a dense, randomly initialized network contains subnetworks that, trained on their own, reach accuracy comparable to the original network in a similar number of steps. To find one: initialize the network, train it, remove the p% of weights with the smallest magnitude, then reset the remaining weights to exactly their initial values. Repeating this over several rounds finds smaller tickets than pruning once. On a Lenet network with MNIST, pruning 20% per round: the subnetwork with 51.3% of the weights learns faster and reaches higher accuracy than the original network; the 21.1% subnetwork learns fastest; smaller still, learning slows, and at 3.6% it falls back to the original network’s level. Overall, winning tickets are only 10% to 20% of the size of the fully connected and convolutional networks they tried on MNIST and CIFAR-10. The key is the initialization: keep exactly the subnetwork’s structure but reinitialize it randomly, and it no longer keeps up with the original network.

![Share of weights left when each round prunes 20%: 51.3% after 3 rounds, 21.1% after 7 rounds, 3.6% after 15 rounds; the 21.1% subnetwork learns fastest, while the 3.6% subnetwork falls back to the original network's level.](hinh/t88-ve-so.svg)

## At large scale

For larger networks, this method is no longer enough. In 2019, Frankle et al. found that for ResNet-50 and Inception-v3 on ImageNet, the weights must be reset to their values at an early step of training rather than at initialization, and the subnetwork only reaches full accuracy once training has become stable to SGD noise. For language models, SparseGPT in 2023 prunes once, with no retraining: OPT-175B and BLOOM-176B can lose at least 50% of their weights with almost no loss of accuracy, and reach 60% sparsity with a negligible rise in perplexity, meaning over 100 billion weights can be ignored at run time; each pruning run takes under 4.5 hours. But unstructured sparsity is hard to speed up on ordinary hardware, so in practice people often use a 2:4 pattern, keeping 2 of every 4 weights. Why such subnetworks exist, and whether they can be found cheaply before training, remain open questions. [SparseGPT paper](https://arxiv.org/abs/2301.00774)

```mermaid
%% alt: The lottery ticket hypothesis. Train a dense network, prune the smallest weights, reset the rest to their initial values, and repeat over several rounds to find a winning subnetwork only 10% to 20% of the size; random reinitialization loses it. At large scale the weights must be reset to an early training step, and language models can be pruned once by 50% to 60%. Why winning tickets exist remains open.
flowchart TD
  D[Dense randomly initialized network] --> T[Train, prune the smallest 20% of weights]
  T --> R[Reset the rest to their initial values]
  R --> T
  R ==> W[Winning ticket: 10% to 20% of the size,<br>lost under random reinitialization]
  W --> L[Large scale: reset to an early step;<br>SparseGPT prunes 50% to 60% at once]
  L ==> O[Why winning tickets exist remains open]
```

### Exercise T88-E1 · Pruning over many rounds

Each round removes 20% of the remaining weights. Compute the share left after 3, 7 and 15 rounds, and compare with the paper’s 51.3%, 21.1% and 3.6%. How many rounds are needed to get below 10%?

<details>
<summary>Solution T88-E1</summary>

After n rounds, 0.8ⁿ is left. 0.8³ = 0.512, that is 51.2%; 0.8⁷ ≈ 0.210, that is 21.0%; 0.8¹⁵ ≈ 0.035, that is 3.5%. The paper’s numbers differ slightly because the output layer, only about 1,000 of Lenet’s 266,000 weights, is pruned at half the rate of the rest. 0.8¹⁰ ≈ 0.107 is still above 10%, and 0.8¹¹ ≈ 0.086 is below, so 11 rounds are needed.

</details>

### Exercise T88-E2 · The cost of finding a ticket

Each round of iterative pruning trains the network to completion. To reach the 21.1% subnetwork after 7 rounds, how many times the cost of one training run is the total? About how many times cheaper is that subnetwork to run than the original, if cost is proportional to the number of weights? Why is this not yet a way to save on training?

<details>
<summary>Solution T88-E2</summary>

7 rounds means 7 training runs, plus a final training run for the winning ticket, about 8 times the cost. At run time, the subnetwork has only 21.1% of the weights, about 1 / 0.211 ≈ 4.7 times cheaper if the hardware can exploit the sparsity. But finding the ticket means training the large network many times, so the hypothesis explains what happens rather than giving a cheaper way to train; finding winning tickets before training remains an open question.

</details>

### Exercise T88-E3 · Pruning a 175-billion-parameter model

A 175-billion-parameter model is pruned to 60% sparsity. How many weights are removed, and how many remain? If each weight is stored in 2 bytes and the cost of recording positions is ignored, the model shrinks from how much to how much? With the 2:4 pattern, what is the sparsity?

<details>
<summary>Solution T88-E3</summary>

Removed: 175 × 0.6 = 105 billion, indeed over 100 billion as the paper says. 70 billion remain. Size goes from 175 × 2 = 350 GB to 70 × 2 = 140 GB. In practice the positions of the remaining weights must also be stored, so the saving is smaller. The 2:4 pattern keeps 2 of 4 weights, that is 50% sparsity, lower than 60% but regular, so hardware can speed it up.

</details>
