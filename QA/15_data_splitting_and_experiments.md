# 15. How the data was split and how the experiments were run

**Q1. How was the data split in the main experiment?**
Each age group was split with stratified 5-fold cross-validation, repeated 3 times.
Example for adults (691 records): each fold has about 138 records. The model trains on about 553 and is tested on about 138. This is done 15 times.

**Q2. What are the steps of one experiment run, in order?**
1. Take the cleaned data of one age group.
2. Split it into folds.
3. For each fold: balance the training part with SMOTENC, tune the settings inside the training part, train the model.
4. Predict the test part and compute the measures.
5. Average the measures over the 15 folds.

**Q3. How do you make sure no test information reaches training?**
All steps that learn from data (SMOTENC, scaling, tuning, choosing the top questions) are done inside the training part. Duplicate records were removed before any split.
