T09 compares selection rates between two groups. But equal selection rates say nothing about whom the model gets wrong: people who deserve to be selected but are turned down, or people who do not but are selected. In 2016, Hardt, Price and Srebro proposed measuring fairness through those very errors, and their paper received the NeurIPS 2026 Test of Time award. This chapter computes these criteria by hand, then shows why no model can meet every criterion at once. [NeurIPS 2026 Test of Time award announcement](https://blog.neurips.cc/2026/12/12/neurips-2026-test-of-time-paper-award/)

## Three ways to measure fairness

Let Y be the true label, for example whether a borrower repays, Ŷ the model’s decision, and A the group. Demographic parity, the criterion of T09, requires the approval rate P(Ŷ = 1) to be equal across groups. Equalized odds requires both the true positive rate P(Ŷ = 1 | Y = 1) and the false positive rate P(Ŷ = 1 | Y = 0) to be equal across groups. Equal opportunity is weaker: it only requires equal true positive rates, so people who really do repay are approved at the same rate whatever their group. Hardt et al. showed how to adjust any model to meet these criteria without retraining: pick a separate threshold for each group on that group’s ROC curve, possibly with randomization. In their FICO credit score example, the common threshold of 620 corresponds to the score at which 82% of people do not default, and such a single threshold makes Black non-defaulters much less likely to be approved than white or Asian ones. [Equality of Opportunity in Supervised Learning paper](https://arxiv.org/abs/1610.02413)

![False positive rate against the base rate p, with positive predictive value 0.6 or 0.7 and false negative rate 0.3. Two groups with base rates of 39% and 51% must have different false positive rates, about 0.30 and 0.49.](hinh/t81-cong-bang-nhom.svg)

## You cannot have it all

Another criterion is predictive parity: among the people the model places in the high-risk group, the share who really are high-risk, called PPV, must be equal across groups. In 2017, Chouldechova derived an identity from the confusion matrix: FPR = p/(1 − p) × (1 − PPV)/PPV × (1 − FNR), where p is the base rate, FPR the false positive rate and FNR the false negative rate. If two groups have different base rates but equal PPV, then FPR and FNR cannot both be equal. In the COMPAS recidivism prediction data, the recidivism rate is 51% for Black defendants and 39% for white defendants, so a tool that achieves predictive parity must have unequal error rates. Choosing a criterion is therefore a decision about values that depends on context, not a technical problem with a single answer. For general-purpose language models, where there is no clear label Y for each answer, how to measure fairness remains an open question. [Chouldechova’s paper](https://arxiv.org/abs/1703.00056)

```mermaid
%% alt: Group fairness criteria. Demographic parity compares approval rates. Equalized odds and equal opportunity compare errors given the true label. Predictive parity compares the precision of positive predictions. When base rates differ, predictive parity and equalized odds cannot both hold, so the choice depends on context.
flowchart TD
  M[A model deciding for two groups] --> D[Demographic parity:<br>equal approval rates]
  M --> E[Equalized odds:<br>equal true and false positive rates]
  M --> P[Predictive parity:<br>equal PPV]
  E --> O[Equal opportunity:<br>equal true positive rates only]
  E ==> X[Different base rates:<br>cannot hold together with equal PPV]
  P ==> X
```

### Exercise T81-E1 · Computing the rates

Group A has 100 people who repay, of whom the model approves 80, and 100 who do not, of whom it approves 20. Group B has 50 people who repay, of whom the model approves 30, and 150 who do not, of whom it approves 15. Compute each group’s approval rate, true positive rate and false positive rate. Which criteria does the model violate?

<details>
<summary>Solution T81-E1</summary>

Group A: approval rate (80 + 20) / 200 = 50%, true positive rate 80 / 100 = 0.8, false positive rate 20 / 100 = 0.2. Group B: approval rate (30 + 15) / 200 = 22.5%, true positive rate 30 / 50 = 0.6, false positive rate 15 / 150 = 0.1. The model violates demographic parity, and also equal opportunity: people in group B who repay are approved only 60% of the time, against 80% in group A. It also violates equalized odds, since the false positive rates differ too.

</details>

### Exercise T81-E2 · Chouldechova’s identity

A tool has PPV = 0.6 and false negative rate FNR = 0.3 in both groups. The base rate is 51% in the first group and 39% in the second. Use the identity FPR = p/(1 − p) × (1 − PPV)/PPV × (1 − FNR) to compute each group’s false positive rate.

<details>
<summary>Solution T81-E2</summary>

(1 − PPV)/PPV = 0.4 / 0.6 ≈ 0.667 and 1 − FNR = 0.7. First group: 0.51 / 0.49 ≈ 1.041, so FPR ≈ 1.041 × 0.667 × 0.7 ≈ 0.49. Second group: 0.39 / 0.61 ≈ 0.639, so FPR ≈ 0.639 × 0.667 × 0.7 ≈ 0.30. The same tool, with the same precision of positive predictions and the same false negative rate, wrongly labels 49% of non-reoffenders in the first group as high-risk, against 30% in the second. To make these two rates equal, one must give up equal PPV or let the FNR differ.

</details>

### Exercise T81-E3 · The cost of equal opportunity

In E1, lower group B’s threshold so its true positive rate rises to 0.8 like group A’s, which raises group B’s false positive rate from 0.1 to 0.2. How many more people in group B who repay are approved, and how many more who do not repay are also approved? What is group B’s approval rate now? Who bears the cost of this adjustment?

<details>
<summary>Solution T81-E3</summary>

50 × (0.8 − 0.6) = 10 more people who repay are approved. 150 × (0.2 − 0.1) = 15 more people who do not repay are also approved. Group B is now approved for 40 + 30 = 70 out of 200, that is 35%. The lender takes on 15 more bad loans; this is what Hardt et al. mean when they say the criterion shifts the cost of poor classification from the disadvantaged group to the decision maker, giving it an incentive to improve accuracy for group B, for example with better data.

</details>
