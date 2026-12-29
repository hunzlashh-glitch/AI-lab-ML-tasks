EDA Summary
- Dataset: Student Performance Dataset
- Prediction target: G3 (Final Grade)
- Original rows: 395
- Original columns: 33
- Numerical columns: 16
- Categorical columns: 17
- Missing values: 0
- Duplicate rows: 0
- Visualization: Histogram of final grades.
Preprocessing Log
Step	Explanation
Dataset copy	Created a separate copy to preserve the raw dataset.
Duplicate removal	No duplicate rows were found.
Missing values	Selected median for numerical inputs and mode for categorical inputs. No values required replacement.
Data types	Numerical columns already had correct data types, so no correction was necessary.
Encoding	Applied one-hot encoding to convert categorical values into numerical values.
Saving	Saved the cleaned dataset as a separate CSV file.