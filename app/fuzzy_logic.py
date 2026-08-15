"""
Fuzzy Logic Layer for Healthcare Predictions
Converts ML prediction scores to interpretable fuzzy risk levels
"""

import numpy as np
import skfuzzy as fuzz
from typing import Tuple, Dict

class FuzzyHealthRiskClassifier:
    """
    Applies fuzzy logic to ML model predictions.
    Converts a continuous probability score (0-1) to fuzzy risk categories.
    """
    
    def __init__(self):
        """Initialize fuzzy membership functions"""
        # Define universe of discourse (0 to 1)
        self.x = np.arange(0, 1.01, 0.01)
        
        # Fuzzy sets for disease risk
        self.low_risk = fuzz.trimf(self.x, [0, 0, 0.35])
        self.medium_risk = fuzz.trimf(self.x, [0.2, 0.5, 0.8])
        self.high_risk = fuzz.trimf(self.x, [0.65, 0.85, 1])
        self.very_high_risk = fuzz.trimf(self.x, [0.8, 1, 1])
    
    def classify(self, prediction_score: float) -> Dict:
        """
        Convert ML prediction score to fuzzy risk classification.
        
        Args:
            prediction_score: Float between 0 and 1 from ML model
        
        Returns:
            Dictionary with fuzzy classification and confidence levels
        """
        # Clip to valid range
        score = np.clip(prediction_score, 0, 1)
        
        # Calculate membership degrees
        low_membership = fuzz.interp_membership(self.x, self.low_risk, score)
        medium_membership = fuzz.interp_membership(self.x, self.medium_risk, score)
        high_membership = fuzz.interp_membership(self.x, self.high_risk, score)
        very_high_membership = fuzz.interp_membership(self.x, self.very_high_risk, score)
        
        # Determine primary risk level (highest membership)
        memberships = {
            "Low": low_membership,
            "Medium": medium_membership,
            "High": high_membership,
            "Very High": very_high_membership
        }
        
        primary_risk = max(memberships, key=memberships.get)
        primary_confidence = memberships[primary_risk]
        
        # Generate recommendations based on risk level
        recommendations = self._get_recommendations(primary_risk)
        
        return {
            "risk_level": primary_risk,
            "confidence": round(primary_confidence * 100, 2),
            "ml_score": round(score * 100, 2),
            "all_memberships": {k: round(v * 100, 2) for k, v in memberships.items()},
            "recommendations": recommendations,
            "color": self._get_color(primary_risk)
        }
    
    def _get_recommendations(self, risk_level: str) -> list:
        """Get healthcare recommendations based on fuzzy risk level"""
        recommendations = {
            "Low": [
                "Continue regular health checkups",
                "Maintain current lifestyle habits",
                "Keep exercise routine (30 min, 5x/week)"
            ],
            "Medium": [
                "Schedule a follow-up appointment with your physician",
                "Monitor health metrics regularly",
                "Increase physical activity gradually",
                "Review diet and nutrition"
            ],
            "High": [
                "🚨 Seek medical consultation urgently",
                "Monitor vital signs daily",
                "Start lifestyle modifications immediately",
                "Consider preventive medication"
            ],
            "Very High": [
                "🚨 URGENT: Consult a specialist immediately",
                "Continuous health monitoring recommended",
                "May require immediate intervention",
                "Emergency services may be needed"
            ]
        }
        return recommendations.get(risk_level, [])
    
    def _get_color(self, risk_level: str) -> str:
        """Map risk level to color for UI"""
        colors = {
            "Low": "green",
            "Medium": "orange",
            "High": "red",
            "Very High": "#8B0000"  # Dark red
        }
        return colors.get(risk_level, "gray")


class FuzzyEnsemblePredictor:
    """
    Combines multiple fuzzy classifiers for robust predictions.
    Can aggregate predictions from multiple models.
    """
    
    def __init__(self):
        self.fuzzy_classifier = FuzzyHealthRiskClassifier()
    
    def aggregate_predictions(self, prediction_scores: list) -> Dict:
        """
        Aggregate multiple prediction scores using fuzzy logic.
        
        Args:
            prediction_scores: List of prediction scores from different models
        
        Returns:
            Aggregated fuzzy classification
        """
        # Average the predictions
        avg_score = np.mean(prediction_scores)
        
        # Calculate fuzzy classification
        result = self.fuzzy_classifier.classify(avg_score)
        
        # Add confidence based on agreement between models
        variance = np.var(prediction_scores)
        agreement = max(0, 1 - variance)  # Higher variance = lower confidence
        
        result["model_agreement"] = round(agreement * 100, 2)
        result["individual_scores"] = [round(s * 100, 2) for s in prediction_scores]
        
        return result


def create_fuzzy_visualizations(prediction_result: Dict) -> str:
    """
    Create HTML string for fuzzy logic visualization.
    """
    risk_level = prediction_result["risk_level"]
    confidence = prediction_result["confidence"]
    color = prediction_result["color"]
    
    html = f"""
    <div style="background-color: {color}; opacity: 0.2; padding: 20px; border-radius: 10px; border-left: 5px solid {color};">
        <h3 style="color: {color}; margin: 0;">Fuzzy Risk Level: <strong>{risk_level}</strong></h3>
        <p style="margin: 5px 0;">Confidence: <strong>{confidence}%</strong></p>
        <p style="margin: 5px 0;">ML Score: <strong>{prediction_result['ml_score']}%</strong></p>
    </div>
    """
    return html
