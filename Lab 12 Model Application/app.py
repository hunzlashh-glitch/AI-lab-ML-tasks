from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)
ROOT = Path(__file__).resolve().parent
model = joblib.load(ROOT / "model.pkl")
features = model.feature_names_in_
data = pd.read_csv(ROOT / "Dataset/student_data.csv").drop(columns="G3")

# The keys are the original CSV headers. The values are friendly form labels.
groups = {
    "Student profile": {
        "school": "School", "sex": "Sex", "age": "Age", "address": "Home area",
        "famsize": "Family size", "Pstatus": "Parents live", "guardian": "Guardian",
        "reason": "Reason for school choice",
    },
    "Academic record": {
        "G1": "First period grade", "G2": "Second period grade",
        "failures": "Past class failures", "absences": "School absences",
        "studytime": "Weekly study time", "traveltime": "Travel time to school",
        "higher": "Plans higher education", "paid": "Paid subject classes",
    },
    "Family and support": {
        "Medu": "Mother's education", "Fedu": "Father's education",
        "Mjob": "Mother's job", "Fjob": "Father's job",
        "schoolsup": "Extra school support", "famsup": "Family study support",
        "internet": "Internet at home", "nursery": "Attended nursery",
    },
    "Daily life": {
        "famrel": "Family relationships", "freetime": "Free time after school",
        "goout": "Going out with friends", "health": "Current health",
        "Dalc": "Weekday alcohol use", "Walc": "Weekend alcohol use",
        "activities": "Extracurricular activities", "romantic": "In a relationship",
    },
}
labels = {key: label for group in groups.values() for key, label in group.items()}
choices = {}
limits = {}
for key in data:
    column = data[key]
    if pd.api.types.is_numeric_dtype(column):
        limits[key] = (int(column.min()), int(column.max()))
    else:
        choices[key] = sorted(column.unique())

# Allow the full grade scale, including endpoints absent in the sample.
limits["G1"] = limits["G2"] = (0, 20)
names = {"GP": "GP", "MS": "MS", "F": "Female", "M": "Male",
         "R": "Rural", "U": "Urban", "GT3": "More than 3", "LE3": "3 or fewer",
         "A": "Apart", "T": "Together"}

# Check the encoding before serving any predictions.
encoded = pd.get_dummies(data, dtype=int)
if (set(labels) != set(data) or len(features) != 58
        or set(encoded) != set(features)):
    raise ValueError("Check the dataset and saved model. Their columns do not match.")


def validate(form):
    values = {}
    errors = {}
    for key in labels:
        value = form.get(key, "")
        if not value.strip():
            errors[key] = "This field is required."
        elif len(form.getlist(key)) != 1:
            errors[key] = "Submit only one value."
        elif key in choices:
            if value in choices[key]:
                values[key] = value
            else:
                errors[key] = "Choose a listed option."
        else:
            low, high = limits[key]
            if not value.isdecimal() or len(value) > 10 or not low <= int(value) <= high:
                errors[key] = f"Enter a whole number from {low} to {high}."
            else:
                values[key] = int(value)
    return values, errors


def prepare_input(values):
    # Example: school=GP creates school_GP=1. Missing indicators become zero.
    row = pd.get_dummies(pd.DataFrame([values]), dtype=int)
    return row.reindex(columns=features, fill_value=0)


@app.route("/", methods=["GET", "POST"])
def index():
    grade = None
    errors = {}
    if request.method == "POST":
        values, errors = validate(request.form)
        if not errors:
            grade = f"{model.predict(prepare_input(values))[0]:.2f}"

    return render_template("index.html", groups=groups, choices=choices,
                           limits=limits, names=names, form=request.form,
                           errors=errors, grade=grade)


if __name__ == "__main__":
    app.run()
