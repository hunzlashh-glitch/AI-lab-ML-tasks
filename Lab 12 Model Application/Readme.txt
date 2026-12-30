LAB 12 - STUDENT PERFORMANCE PREDICTION

Run locally in Windows PowerShell from this project folder.
Use Python 3.14. Run the first command once to install dependencies.
Run the second command each time you want to start the app.

    python -m pip install -r requirements.txt
    python app.py

Open http://127.0.0.1:5000/ and enter all fields. Click Predict to see
the estimated G3 out of 20 at the top. Press Ctrl+C to stop the server.
Use the sample values in Test_results.txt. No accounts or APIs are needed.

How the form matches Lab 10
Dataset/student_data.csv has 395 rows and 33 columns. G3 is the target.
The four groups in app.py pair each CSV name with its visible label.
The 15 integer fields keep their original names and values. Limits come
from the observed minimum and maximum, except G1 and G2 use the full
0-20 grade scale (observed ranges 3-19 and 0-19 respectively).

The other 17 fields use dropdowns populated from unique CSV values.
For example, Urban submits U and Rural submits R. Selecting Urban sets
address_U to 1 and address_R to 0. Each category gets its own column,
including both yes and no. This creates 43 indicators plus 15 numbers.
pandas.get_dummies creates the selected indicators. reindex supplies
zeros for the remaining indicators and orders all 58 columns according
to model.feature_names_in_. Processed/student_data_processed.csv is
the reference used for verification. It is not needed for live inference.

model.pkl is an identical copy of Model/random_forest_model.joblib.
The app loads it once with joblib. No training occurs. The scikit-learn
version in requirements.txt matches the saved model. Only load trusted
model files. Predictions are estimates for classroom use.

Previous lab notes

