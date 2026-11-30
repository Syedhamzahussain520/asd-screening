# 1. The project

**Q1. What is the project about, in two sentences?**
Many studies say that machine learning can find autism traits from a ten-question form with almost 100% accuracy. This project asks what that accuracy really means, and shows that the models only learn how the form is scored.

**Q2. What is the real-world problem?**
A full autism diagnosis needs trained specialists, and many places have too few of them and long waiting times. Short questionnaires are used as a first step. They show who should see a specialist. They do not diagnose.

**Q3. What is the research problem?**
In the public datasets, the label is made from the same ten answers that the model sees.
Example: a toddler with a score above 3 is labelled "ASD traits". A model that learns to add the ten answers gets every case right. So a perfect score may only mean that the model learned the scoring rule.

**Q4. What is the aim?**
To find out what near-perfect accuracy on these datasets means, and whether two newer models (EBM and TabPFN) add anything over simple models.

**Q5. What are the three research questions?**
- RQ1: How well do EBM and TabPFN perform compared with four other models, when data leakage is controlled and when the questionnaire is incomplete or noisy?
- RQ2: How well do the models work when they are trained on one data source and tested on a second one?
- RQ3: Which questions matter most, and do SHAP, LIME and EBM agree on them?

**Q6. What is the short answer to each research question?**
- RQ1: Logistic Regression, EBM and TabPFN are perfect on the full questionnaire, because the label is a sum of the answers. With fewer questions or noisy answers, all six models lose accuracy at the same rate. EBM and TabPFN are not better than Logistic Regression.
- RQ2: Answered only in part. The toddler transfer is almost perfect, but both toddler datasets use the same rule. The second adult dataset is synthetic.
- RQ3: Every question has about the same importance. SHAP repeats the EBM's own numbers. LIME agrees only in some age groups.

**Q7. What is the main message?**
Very high accuracy on these datasets shows that a model has learned a screening rule. It does not show that the model can diagnose autism.

**Q8. What is the research gap?**
The gap is not a lack of accurate models. It is a lack of evidence about what the accuracy means. Earlier studies have three weak points:
- The label comes from the questionnaire, not from a clinician.
- Leakage control is often not reported. One study made extra records before splitting the data.
- No study reports results on data from another source.

**Q9. What does this project add?**
- It checks the label rule on every record and reports a simple baseline next to every model.
- It adds sanity checks, harder settings and a cross-source test.
- It compares three explanation methods on the same records, against a chance level.
- It gives a web tool that shows the questionnaire score first and the model second.
