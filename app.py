from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load ML Model
model = joblib.load("asthma_model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/predict", methods=["POST"])
def predict():

    # Symptoms
    dry_cough = int(request.form["dry_cough"])
    breathing = int(request.form["difficulty_breathing"])
    congestion = int(request.form["nasal_congestion"])
    runny_nose = int(request.form["runny_nose"])

    # Age & Gender
    age_group = request.form["age_group"]
    gender = request.form["gender"]

    # Location Encoding
    location_mapping = {
        "Andheri": 0,
        "Bhandup": 1,
        "BKC": 2,
        "Borivali": 3,
        "Chembur": 4,
        "Colaba": 5,
        "Deonar": 6,
        "Kalyan": 7,
        "Kurla": 8,
        "Sion": 9,
        "Thane (Station)": 10,
        "Worli": 11
    }

    location = location_mapping[request.form["location"]]

    # Time Inputs
    start_month = int(request.form["start_month"])
    stay_duration = int(request.form["stay_duration"])

    # Exposure Inputs
    occupational_level = int(request.form["occupational_level"])
    occupational_hours = int(request.form["occupational_hours"])

    smoking_exposure = int(request.form["smoking_exposure"])

    fur_exposure = int(request.form["fur_exposure"])

    allergies = int(request.form["allergies"])

    family_history = int(request.form["family_history"])

    # Placeholder Features
    exposure_score = 250

    normalized_exposure = 2.5

    severity_mild = 0
    severity_moderate = 1
    severity_none = 0

    # Create Input Data
    input_data = {

        'Dry-Cough': dry_cough,
        'Difficulty-in-Breathing': breathing,
        'Nasal-Congestion': congestion,
        'Runny-Nose': runny_nose,

        'Age_0-9': 1 if age_group == '0-9' else 0,
        'Age_10-19': 1 if age_group == '10-19' else 0,
        'Age_20-24': 1 if age_group == '20-24' else 0,
        'Age_25-59': 1 if age_group == '25-59' else 0,
        'Age_60+': 1 if age_group == '60+' else 0,

        'Gender_Female': 1 if gender == 'Female' else 0,
        'Gender_Male': 1 if gender == 'Male' else 0,

        'Severity_Mild': severity_mild,
        'Severity_Moderate': severity_moderate,
        'Severity_None': severity_none,

        'Location': location,

        'Start_Month': start_month,
        'Stay_Duration': stay_duration,

        'Occupational_Exposure_Level': occupational_level,
        'Occupational_Exposure_Hours': occupational_hours,

        'Exposure_Score': exposure_score,

        'Allergies': allergies,

        'Fur_Animal_Exposure': fur_exposure,

        'Normalized_Exposure': normalized_exposure,

        'Smoking_Exposure': smoking_exposure,

        'Family_History_Score': family_history
    }

    # Convert To DataFrame
    input_df = pd.DataFrame([input_data])

    # Prediction
    prediction = model.predict(input_df)[0]

    probabilities = model.predict_proba(input_df)[0]

    risk_percentage = round(max(probabilities) * 100)

    # Result Logic

    if prediction == "Low":

        result = "Low Risk of Asthma Detected."

        recommendation = """
        Maintain a healthy lifestyle, avoid excessive pollution exposure
        and continue regular physical activity.
        """

    elif prediction == "Moderate":

        result = "Moderate Asthma Risk Detected."

        recommendation = """
        Use N95 masks in polluted areas, practice breathing exercises,
        reduce outdoor exposure during high AQI periods and monitor symptoms regularly.
        """

    elif prediction == "High":

        result = "High Risk of Asthma Detected."

        recommendation = """
        Avoid polluted environments, consult a pulmonologist,
        monitor respiratory symptoms closely and consider medical evaluation.
        """

    else:

        result = "Very High Asthma Risk Detected."

        recommendation = """
        Immediate medical consultation is strongly recommended.
        Avoid outdoor exposure and seek professional respiratory assessment urgently.
        """

    return render_template(
        "index.html",
        prediction_text=result,
        risk_percentage=risk_percentage,
        recommendation=recommendation
    )


if __name__ == "__main__":
    app.run()