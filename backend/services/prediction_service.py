import os
import pandas as pd
from ensemble_predictor import EnsemblePredictor

class PredictionService:
    def __init__(self, models_dir):
        self.models_dir = models_dir
        self.ensemble_genetic = None
        self.ensemble_subclass = None
        self.load_models()

    def load_models(self):
        genetic_path = os.path.join(self.models_dir, "genetic_disorder_ensemble.joblib")
        subclass_path = os.path.join(self.models_dir, "disorder_subclass_ensemble.joblib")

        if os.path.exists(genetic_path):
            self.ensemble_genetic = EnsemblePredictor(genetic_path)
            print("Service: Loaded genetic_disorder_ensemble")

        
        if os.path.exists(subclass_path):
            self.ensemble_subclass = EnsemblePredictor(subclass_path)
            print("Service: Loaded disorder_subclass_ensemble")

    def prepare_input(self, data: dict) -> pd.DataFrame:
        field_mapping = {
            "maternalAge": "Patient Age",
            "paternalAge": "Father's age",
            "bloodCellCount": "Blood cell count (mcL)",
            "whiteBloodCellCount": "White Blood cell count (thousand per microliter)",
            "bloodTestResult": "Blood test result",
            "birthDefects": "Birth defects",
            "symptom1": "Symptom 1",
            "symptom2": "Symptom 2",
            "symptom3": "Symptom 3",
            "symptom4": "Symptom 4",
            "symptom5": "Symptom 5",
            "respiratoryRate": "Respiratory Rate (breaths/min)",
            "heartRate": "Heart Rate (rates/min",
            "gender": "Gender",
            "birthAsphyxia": "Birth asphyxia",
            "folicAcidSupplement": "Folic acid details (peri-Loss am am am am am am am am am am)",
            "maternalIllness": "Maternal gene",
            "radiationExposure": "Radiation exposure (x-ray)",
            "substanceAbuse": "Substance (Alcohol) abuse",
            "assistedConception": "Assisted conception IVF/ART",
            "historyOfAnomalies": "History of anomalies in previous pregnancies",
            "numberOfPreviousAbortions": "No. of previous abortion",
            "parentalConsent": "Parental consent",
        }
        row = {csv_col: data.get(gui_key) for gui_key, csv_col in field_mapping.items()}
        return pd.DataFrame([row])

    def compute_risk_factors(self, data: dict) -> list:
        factors = []
        # (Same logic as in original app.py)
        if data.get("bloodTestResult") == "Abnormal":
            factors.append({"factor": "Abnormal Blood Test", "impact": 0.92, "category": "Critical"})
        elif data.get("bloodTestResult") == "Slightly Abnormal":
            factors.append({"factor": "Slightly Abnormal Blood Test", "impact": 0.55, "category": "Moderate"})

        if data.get("birthDefects") == "Yes":
            factors.append({"factor": "Birth Defects Present", "impact": 0.88, "category": "Critical"})

        symptoms = [data.get(f"symptom{i}") for i in range(1, 6)]
        severe = sum(1 for s in symptoms if s and s != "None")
        if severe >= 3:
            factors.append({"factor": f"{severe} Active Symptoms", "impact": 0.78, "category": "High"})
        elif severe >= 1:
            factors.append({"factor": f"{severe} Active Symptom(s)", "impact": 0.45, "category": "Moderate"})

        maternal_age = data.get("maternalAge", 5)
        if maternal_age > 35 or maternal_age < 20:
            factors.append({"factor": "Maternal Age Risk", "impact": 0.65, "category": "High"})

        if data.get("paternalAge", 30) > 40:
            factors.append({"factor": "Advanced Paternal Age", "impact": 0.52, "category": "Moderate"})

        if data.get("historyOfAnomalies") == "Yes":
            factors.append({"factor": "History of Anomalies", "impact": 0.82, "category": "Critical"})

        if data.get("radiationExposure") == "Yes":
            factors.append({"factor": "Radiation Exposure", "impact": 0.70, "category": "High"})

        if data.get("substanceAbuse") == "Yes":
            factors.append({"factor": "Substance Abuse", "impact": 0.62, "category": "High"})

        factors.sort(key=lambda f: f["impact"], reverse=True)
        return factors

    def predict(self, data: dict):
        if not self.ensemble_genetic or not self.ensemble_subclass:
            raise RuntimeError("Models not loaded")

        input_df = self.prepare_input(data)
        disorder_result = self.ensemble_genetic.predict(input_df)
        subclass_result = self.ensemble_subclass.predict(input_df)

        confidence = max(disorder_result['confidence'], subclass_result['confidence'])
        risk_factors = self.compute_risk_factors(data)

        class_dist = [{"name": n, "probability": p} for n, p in disorder_result['all_probabilities'].items()]
        subclass_dist = [{"name": n, "probability": p} for n, p in subclass_result['all_probabilities'].items()]

        return {
            "geneticDisorder": disorder_result['prediction'],
            "disorderSubclass": subclass_result['prediction'],
            "confidence": confidence,
            "riskFactors": risk_factors,
            "classDistribution": class_dist,
            "subclassDistribution": subclass_dist,
        }
