Titanic Survival Prediction

Open PowerShell in this folder. Your existing Miniconda installation has
the tested packages. Start the app with

    & "$HOME\miniconda3\python.exe" app.py

For a fresh installation with Python 3.14, use these commands instead

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe app.py

Open http://127.0.0.1:5000/ in your browser. Enter the seven details
and click Predict. Press Ctrl+C in PowerShell to stop the server.

Flask loads Model/best_titanic_pipeline.joblib once at startup. It checks
each submission against the allowed categories and numeric ranges seen
in Dataset/train.csv. SibSp and Parch count relatives aboard and must
be whole numbers. Age and Fare accept decimals.

Flask puts valid values into one pandas row using the saved feature order.
The pipeline handles preprocessing and runs the Decision Tree. The page
shows 1 as Predicted to Survive and 0 as Predicted Not to Survive.
The 81.56% figure is overall test accuracy, not an individual probability.
See Test_results.txt for the hypothetical examples and validation checks.

**LAB 13 – TITANIC SURVIVAL PREDICTION**

**Dataset and Feature Selection**

The Kaggle Titanic training dataset contains 891 records and 12 columns. The prediction target is Survived, where 0 represents a non-survivor and 1 represents a survivor.

Selected features: Pclass, Sex, Age, SibSp, Parch, Fare and Embarked. PassengerId, Name, Ticket and Cabin were excluded to simplify the model and avoid unnecessary identifiers and complex features.

**EDA Summary**

- Survivors: 342
- Non-survivors: 549
- Missing Age values: 177
- Missing Cabin values: 687
- Missing Embarked values: 2
- Exact duplicate rows: 0

EDA showed that female passengers and first-class passengers had higher observed survival rates.

**Preprocessing**

Numerical features were processed using median imputation and standard scaling. Categorical features were processed using most-frequent imputation and one-hot encoding. All preprocessing was fitted only on the training data using scikit-learn pipelines to prevent data leakage.

**Train-Test Split**

- Training records: 712 (approximately 80%)
- Testing records: 179 (approximately 20%)
- Random state: 42
- Stratification: Survived target

**Model Configurations and Test Results**

- Logistic Regression (max_iter=1000, random_state=42): 80.45%
- Decision Tree (random_state=42): 81.56%
- Random Forest (100 trees, random_state=42): 81.56%
- SVM (RBF kernel, C=1.0, gamma=scale): 81.56%

**Model Selection**

Decision Tree, Random Forest and SVM tied for the highest test accuracy. Decision Tree was selected from the tied models because it was the first in the comparison table and is relatively interpretable.

**Limitations**

The Decision Tree correctly classified 146 out of 179 test passengers. It incorrectly classified 20 survivors and 13 non-survivors. Selecting a model using only one test split may give an optimistic performance estimate. Cross-validation and an independent final test set could improve evaluation reliability.

**Application Workflow**

The Flask application loads the saved Decision Tree pipeline using joblib, validates seven passenger input features, creates a pandas DataFrame and passes it to the pipeline for preprocessing and prediction. Two valid examples and an invalid missing-input example are documented in Test_results.txt.

**Dataset Source and Reproduction**

https://www.kaggle.com/competitions/titanic/data

Download the Titanic competition dataset, extract train.csv into the Dataset folder, install the required dependencies and run Titanic.ipynb in order.

Code and documentation assistance: ChatGPT and AI coding agent.