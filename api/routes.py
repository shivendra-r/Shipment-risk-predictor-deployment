from flask import Blueprint,request,jsonify
from services.prediction_service import predict

api = Blueprint("api",__name__)

@api.route("/health",methods=["GET"])
def health():

    return jsonify({"status":"API running"})


@api.route("/predict",methods=["POST"])
def prediction():

    data = request.json

    result = predict(data)

    return jsonify(result)


@api.route("/batch_predict",methods=["POST"])
def batch():

    shipments = request.json

    results = []

    for s in shipments:
        results.append(predict(s))

    return jsonify(results)