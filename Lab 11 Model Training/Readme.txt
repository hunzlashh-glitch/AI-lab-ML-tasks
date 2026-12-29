LAB 11 – MACHINE LEARNING MODEL TRAINING AND EVALUATION

Dataset Information
- Dataset: Student Performance Dataset
- Source: Same processed dataset as Lab 10
- Total records: 395
- Input features: 58
- Prediction target: G3 (Final Grade)
- Task type: Regression

Train-Test Split
- Training data: 80% (316 records)
- Testing data: 20% (79 records)
- Random state: 42

Model Information
- Model: Random Forest Regressor
- Number of decision trees: 100
- Library: Scikit-learn

Test Set Evaluation
- MAE: 1.1967
- RMSE: 1.9981
- R-Squared: 0.8053

Interpretation
The model predicts final grades with an average absolute error of approximately 1.20 grade points and explains 80.53% of the variation in final grades on the test dataset.

Limitation and Improvement
The dataset is relatively small. Collecting more student records and tuning model hyperparameters could improve performance. Previous grades G1 and G2 must be available for the current model to make predictions.

Model Saving and Verification
The trained model was saved as Model/random_forest_model.joblib using joblib. The saved model was successfully loaded and verified to produce identical predictions.