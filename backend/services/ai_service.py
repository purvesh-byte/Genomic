import os
from openai import OpenAI

class AIService:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.client = OpenAI(api_key=self.api_key) if self.api_key else None

    def generate_insights(self, patient_data, prediction_results):
        """Generate AI insights using OpenAI."""
        if not self.client:
            return "AI Insights currently unavailable (API key missing)."

        prompt = f"""
        Analyze the following genetic prediction results for a patient:
        
        Patient Data: {patient_data}
        Predicted Genetic Disorder: {prediction_results.get('geneticDisorder')}
        Predicted Subclass: {prediction_results.get('disorderSubclass')}
        Confidence: {prediction_results.get('confidence')}
        Risk Factors: {prediction_results.get('riskFactors')}

        Provide a concise, professional medical summary (3-4 sentences) explaining:
        1. The significance of the predicted disorder.
        2. How the key risk factors contributed to this prediction.
        3. A brief recommendation for next steps (e.g., specific clinical tests).
        
        Format as plain text. Do not include patient names.
        """

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a professional genetic counselor AI."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=250
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error generating AI insights: {str(e)}"
