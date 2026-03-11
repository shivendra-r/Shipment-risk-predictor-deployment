from flask import Flask, render_template, request
from api.routes import api
from services.prediction_service import predict

app = Flask(__name__)

app.register_blueprint(api)


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/predict-ui", methods=["POST"])
def predict_ui():

    data = request.form.to_dict()

    for k in data:
        data[k] = float(data[k])

    result = predict(data)

    return render_template(
        "result.html",
        probability=result["sla_breach_probability"],
        risk=result["risk_bucket"],
        action=result["recommended_action"]
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)