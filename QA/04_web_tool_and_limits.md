# 4. Web tool, ethics and limits

**Q1. What is the web tool?**
A small web app built with Streamlit. The user picks an age group and answers ten questions. It has four pages: Home, Screening, Model Performance and About. It is a research demonstration. It is not a clinical tool.

**Q2. What does the result page show?**
1. The questionnaire score and the cut-off. This is the main result.
2. The model output, with a note that it is not the chance that the person has autism.
3. A chart that shows which answers pushed the model output up or down.

**Q3. Why is the score shown first and not the model?**
Because on the full questionnaire the model adds nothing to the score. The scoring rule is already 100% correct. The model is there to show how a readable model explains itself.

**Q4. Does the tool store my answers?**
No. The answers are only used to make the result on the screen. Nothing is saved, and the tool asks for no name or contact details.

**Q5. Is the tool a medical device?**
No. It has not been assessed or approved. In the United Kingdom, software that helps to screen for a health condition can count as a medical device, and real use would need approval. The tool says on every page that the result is not a diagnosis.

**Q6. What are the main limitations?**
- The labels are screening results, not clinical diagnoses. This is the biggest limit.
- There is no independent second dataset. One shares the label rule and the other is synthetic.
- The adolescent dataset has only 101 records.
- The fairness check rests on very few cases.
- The tool was not tested with clinicians or families.

**Q7. What is the future work?**
- Repeat the study on data with diagnoses confirmed by clinicians.
- Use larger and more varied samples.
- Test the web tool with clinicians and families.
