# 13. Related work and research gap

**Q1. What are the weak points of the earlier studies?**
1. The label: it comes from the questionnaire score, not from a clinician. Two studies (Bala, Hossain) removed the total score from the inputs, but the ten answers still fix the label.
2. Leakage: other leakage risks are seldom discussed. One study made extra records before splitting the data.
3. Testing: none of the studies in the table reports a test on data from a different source, and several use a single split.
4. Explanations: usually one tool (SHAP) is used and it is not checked against a second tool.

**Q2. So what exactly is the gap?**
The gap is not a lack of accurate models. It is a lack of evidence about what the reported accuracy means.

**Q3. How does this project fill the gap?**
- It reports a scoring-rule baseline and sanity checks.
- It controls leakage in every step.
- It adds harder settings and a cross-source test.
- It checks three explanation methods against the level expected by chance.
