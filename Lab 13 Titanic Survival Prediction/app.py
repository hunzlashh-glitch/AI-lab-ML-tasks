from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Load the fitted pipeline once, even when the app starts from another folder.
model_path = Path(__file__).parent / "Model" / "best_titanic_pipeline.joblib"
pipeline = joblib.load(model_path)

# The form and server share the same choices and observed training ranges.
choices = {
    "Pclass": {"1": "1st class", "2": "2nd class", "3": "3rd class"},
    "Sex": {"male": "Male", "female": "Female"},
    "Embarked": {"C": "Cherbourg (C)", "Q": "Queenstown (Q)", "S": "Southampton (S)"},
}
limits = {
    "Age": (0.42, 80),
    "SibSp": (0, 8),
    "Parch": (0, 6),
    "Fare": (0, 512.3292),
}
labels = {
    "Pclass": "Passenger class", "Sex": "Sex", "Embarked": "Embarkation port",
    "Age": "Age (years)", "SibSp": "Siblings / spouses",
    "Parch": "Parents / children", "Fare": "Fare (£)",
}


def validate(form):
    passenger = {}
    errors = {}
    for field, label in labels.items():
        value = form.get(field, "").strip()
        if not value:
            errors[field] = f"{label} is required."
        elif field in choices:
            if value not in choices[field]:
                errors[field] = "Select one of the listed options."
            else:
                passenger[field] = int(value) if field == "Pclass" else value
        else:
            low, high = limits[field]
            whole = field in ("SibSp", "Parch")
            try:
                if "_" in value:
                    raise ValueError
                number = int(value) if whole else float(value)
            except ValueError:
                errors[field] = "Enter a whole number." if whole else "Enter a number."
                continue
            if not low <= number <= high:
                errors[field] = f"Enter a value between {low} and {high}."
            else:
                passenger[field] = number
    return passenger, errors


@app.route("/", methods=["GET", "POST"])
def index():
    errors = {}
    result = None
    if request.method == "POST":
        passenger, errors = validate(request.form)
        if not errors:
            # Use the saved feature order. The pipeline handles all preprocessing.
            row = pd.DataFrame([passenger], columns=pipeline.feature_names_in_)
            prediction = pipeline.predict(row)[0]
            result = "Predicted to Survive" if prediction == 1 else "Predicted Not to Survive"

    return render_template("index.html", labels=labels, choices=choices,
                           limits=limits, errors=errors, result=result)


if __name__ == "__main__":
    app.run()
