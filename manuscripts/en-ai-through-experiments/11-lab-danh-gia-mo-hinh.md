This capstone evaluates, from start to finish, a model that detects faulty invoices before it goes into use. It reuses the confusion matrix from T03, the test set from T04, the base rate from T05, the comparison by group from T09 and the sample size from T10. The final question is not “is the model good?” but “at which threshold does using the model cost least, and who does it get wrong?” [Confusion matrix, English Wikipedia](https://en.wikipedia.org/wiki/Confusion_matrix)

## The evaluation file

The accounts department of a chain with two branches receives about 2,000 invoices a month. About 5% contain errors such as a wrong tax code, a wrong unit price or a wrong total. A model scores each invoice, and an accountant checks the invoices it flags. Checking one invoice costs about 20,000 VND of staff time. An error that slips through costs an average of 500,000 VND to fix later.

The test set is 2,000 invoices from one month that the model did not see during training, all checked by hand. There are 100 faulty invoices, 60 at branch A and 40 at branch B. At the default threshold, the model flags 150 invoices and catches 80 faulty ones: 54 at branch A and 26 at branch B. At a lower threshold, the model flags 300 invoices and catches 92 faulty ones.

## Three questions to answer

First, what are the metrics on the test set, and how do they compare with the 5% base rate? Second, with the given costs, which threshold costs least, compared with the two ways of not using the model, checking everything or checking nothing? Third, does the model catch errors equally at both branches, and is there enough data to conclude? Answer each question with numbers, then write a three-sentence recommendation.

### Exercise T11-E1 · Metrics at the default threshold

Build the confusion matrix and calculate accuracy, precision and recall at the default threshold. Compare the precision with the base rate.

<details>
<summary>Solution T11-E1</summary>

TP = 80, FP = 150 − 80 = 70, FN = 100 − 80 = 20, TN = 2,000 − 80 − 70 − 20 = 1,830. Accuracy (80 + 1,830) / 2,000 = 95.5%, only 0.5 points above the 95% of a “model” that flags nothing, so this figure says almost nothing. Precision 80 / 150 ≈ 53.3%, recall 80 / 100 = 80%. With random checks, only 5% of the invoices checked would be faulty. The model raises that share more than tenfold.

</details>

### Exercise T11-E2 · Choosing the threshold by cost

Calculate the total monthly cost of four options: check everything, check nothing, the default threshold and the lower threshold. Which should be chosen?

<details>
<summary>Solution T11-E2</summary>

Check everything: 2,000 × 20,000 = 40 million VND, with no errors slipping through. Check nothing: 100 × 500,000 = 50 million VND. Default threshold: 150 × 20,000 + 20 × 500,000 = 3 + 10 = 13 million VND. Lower threshold: 300 × 20,000 + 8 × 500,000 = 6 + 4 = 10 million VND. The lower threshold is cheapest even though its precision is only 92 / 300 ≈ 30.7%, because each missed error costs 25 times as much as one check. The best threshold depends on the costs, not on one attractive metric.

</details>

### Exercise T11-E3 · Two branches

At the default threshold, calculate the recall at each branch. Is the gap a concern, and what should be done?

<details>
<summary>Solution T11-E3</summary>

Branch A: 54 / 60 = 90%. Branch B: 26 / 40 = 65%. Errors at branch B slip through about 3.5 times as often (35% against 10%). With only 40 errors, the confidence interval around 65% is wide, about ±15 points, but even its upper end of about 80% is still below 90%. Look for the cause, for example branch B using a different invoice template or appearing rarely in the training data. Report metrics for each branch, and collect more checked data from branch B before drawing conclusions.

</details>
