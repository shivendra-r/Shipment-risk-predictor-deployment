import joblib
import numpy as np

# load models
rf_model = joblib.load("models/random_forest.pkl")
nb_model = joblib.load("models/naive_bayes.pkl")

# load feature order
features = joblib.load("models/features.pkl")


def risk_bucket(prob):

    if prob < 0.30:
        return "Low Risk"
    elif prob < 0.70:
        return "Medium Risk"
    else:
        return "High Risk"


def action_message(bucket):

    if bucket == "Low Risk":
        return [
        "The shipment currently shows a very low probability of SLA breach.",
        "Continue monitoring the shipment under normal logistics procedures.",
        "Ensure the carrier follows the planned delivery schedule.",
        "No immediate operational intervention is required at this stage."
        ]

    elif bucket == "Medium Risk":
        return [
        "There is a moderate chance that the shipment may experience delivery delays.",
        "The logistics team should closely monitor the shipment's progress.",
        "Proactively communicate with the carrier to confirm the delivery timeline.",
        "Prepare contingency plans in case operational disruptions occur."
        ]

    else:
        return [
        "This shipment shows a high probability of breaching the SLA timeline.",
        "Immediate escalation to the logistics operations team is recommended.",
        "Contact the carrier to identify the root cause of the delay risk.",
        "Consider rerouting, prioritization, or operational intervention to avoid SLA breach."
        ]


def predict(data):

    values = [float(data.get(f,0)) for f in features]

    arr = np.array(values).reshape(1,-1)

    try:
        prob = rf_model.predict_proba(arr)[0][1]
    except:
        prob = nb_model.predict_proba(arr)[0][1]

    prob = round(float(prob),2)

    bucket = risk_bucket(prob)

    actions = action_message(bucket)

    return {
        "sla_breach_probability":prob,
        "risk_bucket":bucket,
        "recommended_action":actions
    }