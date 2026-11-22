# 4. Measures and statistics

**Q1. Why is recall the most important measure for screening?**
A missed case gets no follow-up. A false alarm only leads to one more check.

**Q2. What is PR-AUC and why was it added?**
Area under the precision-recall curve. It looks only at the positive class, so it is a better guide when the classes are unbalanced. A model that guesses gets a PR-AUC equal to the share of positive cases.
Example: for adults, guessing gives about 0.27. The models got 0.99 to 1.00.

**Q3. Why are Friedman and Nemenyi only a "description" here?**
These tests assume that the blocks are independent, usually separate datasets. Here the blocks are 15 folds of the same dataset, and the folds share training records. So the p-values come out too small. The supervisor pointed this out.

**Q4. What is the corrected resampled t-test?**
A t-test made for cross-validation results. It makes the variance bigger to allow for the fact that folds share training data. It was proposed by Nadeau and Bengio. The conclusions of this project are based on it.

**Q5. What is the Holm correction?**
When many tests are run, some look significant only by luck. The Holm correction makes the p-values bigger to allow for that.
Example: three p-values 0.01, 0.04 and 0.30 become 0.03, 0.08 and 0.30.
