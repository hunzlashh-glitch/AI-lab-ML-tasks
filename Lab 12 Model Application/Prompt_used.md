Create a beginner-friendly, single-page Python Flask web application for my Artificial Intelligence Lab 12 assignment.

**Project Information**

- Project name: Student Performance Prediction
- Dataset: Student Performance Dataset used in Labs 9, 10 and 11
- Prediction target: G3 (Final Grade)
- Task type: Regression
- Trained model: Random Forest Regressor
- Saved model file: model.pkl
- Original dataset: Dataset/student_data.csv
- Processed dataset: Processed/student_data_processed.csv
- Original dataset shape: 395 rows and 33 columns
- Trained model input features: 58 numerical features

**Application Requirements**

1. Create a single-page Flask application using Python, HTML and CSS.
2. Load the existing model.pkl file using joblib. Do not train a new model.
3. Provide input fields for all 32 original input features. Use numerical inputs for numerical features and dropdown menus for categorical features.
4. Convert categorical inputs into the same one-hot encoded features used in Lab 10.
5. Use model.feature_names_in_ to ensure the prediction dataframe contains exactly 58 features in the correct order.
6. Do not include G3 as an input field because it is the prediction target.
7. Add a Predict button and display the predicted final grade clearly on the same page.
8. Validate all inputs on the server side. Reject missing values, invalid numbers, out-of-range grades and unknown categorical values. Display helpful error messages instead of crashing.
9. Use the original dataset to identify existing categories and suitable numerical ranges. Explain the mapping between the form fields and encoded model features.
10. Create a simple, clean and responsive interface with grouped input fields.
11. Create a requirements.txt file containing the necessary Python libraries. Maintain compatibility with the scikit-learn version used to train the saved model.
12. Include instructions for running the application locally.
13. Provide two valid test examples and one invalid example, including their expected behavior.
14. Do not use external APIs, API keys, credentials or private data.

**Required Files**

- app.py
- templates/index.html
- static/style.css
- requirements.txt
- Readme.txt
- Test_results.txt

Use simple, readable code with comments suitable for a university student. Preserve the existing dataset and saved model files.