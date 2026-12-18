A spam filter is a classification model: each email is labelled “spam” or “not spam”. The sentence “the model is 94% accurate” sounds good but does not say enough. This chapter builds a confusion matrix, calculates accuracy, precision and recall, then shows how changing the threshold moves those metrics in opposite directions. [Precision and recall, English Wikipedia](https://en.wikipedia.org/wiki/Precision_and_recall)

## The confusion matrix

The filter is tested on 1,000 emails labelled by people, 200 of which are spam. The filter flags 180 emails, and 160 of them really are spam. The four cells of the confusion matrix are: true positives TP = 160 (spam blocked), false positives FP = 20 (normal emails blocked by mistake), false negatives FN = 40 (spam that reaches the inbox) and true negatives TN = 780.

Accuracy is (TP + TN) / total = 940 / 1,000 = 94%. Precision is TP / (TP + FP) = 160 / 180 ≈ 88.9%: of the blocked emails, how many really are spam. Recall is TP / (TP + FN) = 160 / 200 = 80%: of the spam emails, how many the filter catches. The F1 score = 2 × P × R / (P + R) ≈ 0.842 combines the two into one number when needed.

## The threshold and the cost of each error

A real filter usually gives each email a score from 0 to 1 and blocks it when the score passes a threshold. Raising the threshold blocks fewer emails. A stricter threshold flags only 120 emails, 115 of them spam. Precision rises to 115 / 120 ≈ 95.8%, but recall falls to 115 / 200 = 57.5%. Accuracy becomes (115 + 795) / 1,000 = 91%.

Choosing a threshold is choosing which errors to accept. With spam, blocking a work email by mistake is usually worse than letting an advert through, so precision comes first. With a screening test for a disease, missing a sick person is usually worse, so recall comes first. No single metric replaces the question: which error costs more, and who pays for it?

### Exercise T03-E1 · Four metrics

Another filter runs on the same 1,000 emails and flags 250, of which 190 are spam. Build the confusion matrix and calculate accuracy, precision and recall.

<details>
<summary>Solution T03-E1</summary>

TP = 190, FP = 60, FN = 10, TN = 740. Accuracy (190 + 740) / 1,000 = 93%. Precision 190 / 250 = 76%. Recall 190 / 200 = 95%. This filter catches almost all spam but blocks 60 normal emails, three times as many as the first filter.

</details>

### Exercise T03-E2 · The model that does nothing

A “filter” blocks no emails at all. Calculate its accuracy and recall. What is the lesson?

<details>
<summary>Solution T03-E2</summary>

TP = 0, FP = 0, FN = 200, TN = 800. Accuracy 80%, recall 0%. The accuracy is high partly just because most emails are not spam. When the two classes are unbalanced, always report precision and recall as well, and compare with the model that does nothing.

</details>

### Exercise T03-E3 · Choosing a threshold for a hospital

A model reads chest X-rays and flags suspected pneumonia for a doctor to review. Should it favour precision or recall? State the cost of that choice.

<details>
<summary>Solution T03-E3</summary>

Favour recall, because missing a sick patient can be dangerous, while a false alarm only means the doctor looks at one more image. The cost is many false alarms. If there are too many, the doctor may tire and ignore real alarms too. So precision must still be measured, and the number of cases to review each day must be capped.

</details>
