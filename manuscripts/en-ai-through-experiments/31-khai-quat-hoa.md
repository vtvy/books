This part turns to theoretical questions that are still open. The first is why huge neural networks generalize at all. According to T04, a model with too many parameters will overfit. Yet networks with more parameters than training examples still do well on new data. This chapter looks at three observations that shake the old understanding: networks can memorize random labels, the error curve shows double descent, and the phenomenon called “grokking”. [Zhang et al.’s paper](https://arxiv.org/abs/1611.03530)

## Memorizing even random labels

In 2016, Zhang et al. took an image dataset, shuffled the labels completely at random, then trained the same networks used for the original dataset. The networks still reached nearly 100% on the training set, so they could memorize even meaningless labels. On the test set, they were right only at chance level. With 10 classes, that level is about 10%. With the same architecture and the same training method, the network generalized well when the labels were real, and did not when they were random. So the ability to generalize does not lie in the architecture or the number of parameters alone. It also depends on the data, and on how the training algorithm picks one solution among the countless solutions that fit the data. Classical theoretical bounds based on how “rich” a model family is often give useless results for large networks.

## Double descent and grokking

Belkin et al. in 2019 plotted test error against model complexity and saw a strange curve. At first the error falls and then rises, as in the textbooks. The error peaks around the interpolation threshold, where the model is just able to fit every training example exactly. After that the error falls again as the model grows. Nakkiran et al. found the same phenomenon in deep networks in the same year, both in model size and in the number of training steps. [Belkin et al.’s paper](https://arxiv.org/abs/1812.11118) · [Deep double descent paper](https://arxiv.org/abs/1912.02292)

![Illustrative curves. Training error falls to 0 at the interpolation threshold, where the number of parameters equals the number of examples. Test error falls slightly, shoots up to a peak at that threshold, then falls lower than before.](hinh/t31-giam-kep.svg)

One intuitive explanation: right at the threshold, there is only one way to fit every point, usually a twisted curve. With more parameters, there are countless ways to fit, and gradient descent tends to pick the “smoothest” one. Grokking, described by Power et al. in 2022, is a version of this over time. On small arithmetic problems, the network memorizes the training set early, then only much later suddenly manages to generalize. [Grokking paper](https://arxiv.org/abs/2201.02177) The field still has no complete theory of when and why large networks generalize well.

### Exercise T31-E1 · The generalization gap

A network reaches 100% on a training set with random labels for 10 classes and 10% on the test set. With real labels, it reaches 100% and 95%. Calculate the gap between training and test accuracy in both cases. What does this say about looking only at training accuracy?

<details>
<summary>Solution T31-E1</summary>

Random labels: a gap of 90 percentage points. Real labels: 5 points. Training accuracy is the same in both, so it tells you nothing about the ability to generalize. You have to measure on data the model has not seen, as in T04.

</details>

### Exercise T31-E2 · The interpolation threshold

There are 10 data points with different x-coordinates. A polynomial of what degree can pass exactly through all 10 points? How many ways can a polynomial of degree 20 pass through all 10 points? If you choose the one with the smallest coefficients, what might happen?

<details>
<summary>Solution T31-E2</summary>

A polynomial of degree 9 has 10 coefficients, exactly the number of points, so there is exactly one polynomial through all 10 points. That is the interpolation threshold, and this curve often swings wildly between the points. A polynomial of degree 20 has 21 coefficients but only 10 constraints, so there are countless ways through. Choosing the one with the smallest coefficients usually gives a smoother curve that swings less. This is a miniature version of double descent.

</details>

### Exercise T31-E3 · Stop early or keep training

A team sees the test error start to rise after 1,000 steps and stops training. Based on double descent and grokking, give one reason to try training longer, and one reason not to.

<details>
<summary>Solution T31-E3</summary>

Reason to keep going: double descent in the number of steps, and grokking, show that test error can fall again after a peak, especially with regularization such as weight decay. Reason not to: nothing guarantees the error will fall again on this problem, and training longer costs compute. A well-founded approach is to try a longer run on a small model, save the model at many points, then choose by the error on the validation set.

</details>
