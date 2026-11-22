# 1. Project overview

**Q1. What is the project about, in one or two sentences?**
Many papers say that machine learning can find autism with almost 100% accuracy from a short questionnaire. This project checks what that accuracy really means, compares six models in a fair way, and builds a small web tool.

**Q2. What is the real-world problem?**
A full autism diagnosis needs trained specialists and several visits, and waiting lists are long. So a quick first check, called screening, is used to decide who should see a specialist.

**Q3. What is screening? Is it the same as diagnosis?**
No. Screening is a quick first check. It only says "this person may need a full assessment". A diagnosis is made by a qualified clinician after a full assessment.

**Q4. What is the research problem?**
In the public datasets, the label (ASD traits: yes or no) is made from the same ten answers that the model gets as input. So a model can get almost 100% just by learning to add up the answers. Earlier papers present this as if the model can detect autism.

**Q5. What are the three research questions?**
- RQ1: How well do EBM and TabPFN perform compared with the four other models in the four age groups, when data leakage is controlled and when the questionnaire is incomplete or noisy?
- RQ2: How well do the models work when they are trained on one data source and tested on a second source for the same age group?
- RQ3: Which screening questions matter most for the predictions, and do SHAP, LIME and EBM agree on them?

**Q6. What is the short answer to each research question?**
- RQ1: Logistic Regression, EBM and TabPFN get perfect scores on the full questionnaire, because the label is a sum of the answers. In harder settings all six models lose accuracy at a similar rate. EBM and TabPFN are as good as Logistic Regression but not better. EBM gives the most trustworthy probabilities.
- RQ2: Answered only in part. Toddler models transfer almost perfectly, but both toddler datasets use the same rule. The second adult dataset is synthetic, so it is not an independent test.
- RQ3: Every question gets about the same importance. SHAP repeats the EBM values. LIME agrees on the top five questions only in some age groups.

**Q7. What is the main message of the project?**
Very high accuracy on these public datasets shows that a model has learned a screening rule. It does not show that the model can diagnose autism.
