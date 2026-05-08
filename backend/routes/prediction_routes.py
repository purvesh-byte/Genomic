from flask import Blueprint, request, jsonify
from services.prediction_service import PredictionService
from services.ai_service import AIService
from utils.database import mongo
import os
from datetime import datetime

prediction_bp = Blueprint('prediction', __name__)

# Initialize services
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODELS_DIR = os.path.join(BASE_DIR, "models")
prediction_service = PredictionService(MODELS_DIR)
ai_service = AIService()

@prediction_bp.route("/predict", methods=["POST"])
def predict():
    data = request.json
    if not data:
        return jsonify({"error": "No input data provided"}), 400

    try:
        # 1. Run MLP Prediction
        result = prediction_service.predict(data)

        # 2. Get AI Insights
        insights = ai_service.generate_insights(data, result)
        result['aiInsights'] = insights

        # 3. Save to MongoDB
        prediction_record = {
            "patientData": data,
            "prediction": result,
            "timestamp": datetime.utcnow()
        }
        mongo.db.predictions.insert_one(prediction_record)

        return jsonify(result)

    except RuntimeError as e:
        return jsonify({"error": str(e)}), 503
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@prediction_bp.route("/history", methods=["GET"])
def get_history():
    try:
        history = list(mongo.db.predictions.find().sort("timestamp", -1).limit(10))
        for record in history:
            record["_id"] = str(record["_id"])
        return jsonify(history)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@prediction_bp.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "disorder_model_loaded": prediction_service.ensemble_genetic is not None,
        "subclass_model_loaded": prediction_service.ensemble_subclass is not None,
    })
