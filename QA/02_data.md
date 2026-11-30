# 2. Data

**Q1. How many datasets are used?**
Six public datasets. Four are the main datasets, one for each age group. Two more are used only for the cross-source test.

**Q2. What are the four main datasets?**
They were shared by Fadi Thabtah and collected with a mobile app called ASDTests.
- Toddlers (12 to 36 months), from Kaggle, 1,054 records.
- Children (4 to 11 years), from the UCI repository, 292 records.
- Adolescents (12 to 16 years), from the UCI repository, 104 records.
- Adults (17 years and over), from the UCI repository, 704 records.

**Q3. What are the two extra datasets?**
- Toddlers from Saudi Arabia, collected with an online form in Arabic, 506 records.
- Adults from a Kaggle competition, 800 records. This one is synthetic. It was generated from the UCI adult data.

**Q4. How is the label made?**
The ten scores are added up. If the total is above the cut-off, the label is "ASD traits".
- Q-CHAT-10 (toddlers): a score above 3.
- AQ-10 (children, adolescents, adults): a score above 6.
Example: an adult with a score of 7 is labelled positive. An adult with a score of 6 is labelled negative.

**Q5. How do you know the label is made this way?**
The dataset description says so, and I checked it for every row. The rule matches the label in 100% of records in the four main datasets and in the Saudi data. In the Kaggle adult data it matches in 80.5% of records.

**Q6. What cleaning was done?**
1. All six files were given the same column names.
2. Exact duplicate records were removed.
3. Records with a missing age, or an age outside the range of the questionnaire, were removed.
4. Ethnicity spellings were fixed.
5. Yes and no values were changed to 1 and 0.

**Q7. How many records are left after cleaning?**
- Toddler: 973 (70.9% positive)
- Child: 280 (47.5% positive)
- Adolescent: 101 (59.4% positive)
- Adult: 691 (26.8% positive)
- Toddler, Saudi: 443 (69.1% positive)
- Adult, Kaggle: 606 (21.3% positive)

**Q8. Which columns are given to the models?**
The ten answers, age, sex, jaundice at birth and family history of autism. That is 14 inputs.

**Q9. How many records were removed from each dataset, and why?**
Only two reasons were used: exact duplicates, and a missing or out-of-range age. Nothing else was removed.

| Dataset | Before | Duplicates | Age missing | Age out of range | After |
|---|---|---|---|---|---|
| Toddler | 1,054 | 81 | 0 | 0 | 973 |
| Child | 292 | 8 | 4 | 0 | 280 |
| Adolescent | 104 | 3 | 0 | 0 | 101 |
| Adult | 704 | 10 | 2 | 1 | 691 |
| Toddler, Saudi | 506 | 63 | 0 | 0 | 443 |
| Adult, Kaggle | 800 | 0 | 0 | 194 | 606 |

Example: the Kaggle adult data lost 194 records because the age was below 17, which is too young for the adult questionnaire.
