"""
Hybrid Assistant:
- Rule-based if–else chatbot for greenhouse, crop, environment questions
- Gemini AI fallback for all other questions
"""

import os
import sys
from typing import Dict, Any, List
import google.generativeai as genai

# Add project root
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import CROP_TEMP_RANGES


class LLMAssistant:

    def __init__(self):
        # ✅ Gemini setup
        genai.configure(api_key="AIzaSyB37z6jhwje9XMUxiHDGydIWpdCCJWjKhY")
        self.gemini = genai.GenerativeModel("gemini-2.5-flash")

        print("✅ Hybrid Assistant initialized (Rule-based + Gemini)")

    # ---------------------------------------------------
    # MAIN ENTRY POINT
    # ---------------------------------------------------
    def ask(self, question: str) -> str:
        """
        First try rule-based system.
        If not matched → use Gemini.
        """
        rule_answer = self._rule_based_response(question)

        if rule_answer is not None:
            return rule_answer

        # 🔥 fallback to Gemini
        return self._ask_gemini(question)

    # ---------------------------------------------------
    # RULE-BASED CHATBOT
    # ---------------------------------------------------
    def _rule_based_response(self, question: str):
        question_lower = question.lower()

        # -------------------------------
        # Temperature ranges for crops
        # -------------------------------
        if "temperature" in question_lower and "tomato" in question_lower:
            return (
                "Tomatoes grow best in temperatures between 21-27°C (70-80°F) during the day "
                "and 15-18°C (60-65°F) at night. In your region, based on the current data, "
                "you should ensure greenhouse temperatures stay within this range for optimal growth."
            )

        if "temperature" in question_lower and "lettuce" in question_lower:
            return (
                "Lettuce prefers cooler temperatures between 15-20°C (60-68°F). "
                "It will bolt (go to seed) in temperatures above 24°C (75°F). "
                "In your region, you may need to provide shade and cooling during warmer months."
            )

        if "temperature" in question_lower and "cucumber" in question_lower:
            return (
                "Cucumbers thrive in temperatures between 18-25°C (65-77°F). "
                "They need warm conditions but can be damaged by excessive heat. "
                "Ensure good ventilation during peak summer temperatures."
            )

        if "temperature" in question_lower and "pepper" in question_lower:
            return (
                "Bell peppers grow best in temperatures between 18-24°C (65-75°F) during the day "
                "and 15-18°C (60-65°F) at night. They need consistent warmth but can drop flowers "
                "if temperatures exceed 32°C (90°F)."
            )

        if "temperature" in question_lower and "spinach" in question_lower:
            return (
                "Spinach is a cool-weather crop that grows best between 10-20°C (50-68°F). "
                "It will bolt quickly in high temperatures. Consider growing spinach during "
                "cooler seasons or providing adequate shade."
            )

        # -------------------------------
        # Assistant identity
        # -------------------------------
        if (
            "who are you" in question_lower
            or "what is your name" in question_lower
            or "tell me about yourself" in question_lower
            or "who r u" in question_lower
            or "what are you" in question_lower
            or "about you" in question_lower
            or "introduce yourself" in question_lower
            or "your name" in question_lower
        ):
            return (
                "I am the Greenhouse Intelligence Assistant, designed by Gagan R to support greenhouse "
                "management, crop monitoring, and environmental decision-making. "
                "I was developed by Gagan R and team to provide smart, reliable, and "
                "AI-assisted guidance for sustainable agriculture."
            )

        # -------------------------------
        # Soil moisture
        # -------------------------------
        if "moisture" in question_lower or "watering" in question_lower:
            return (
                "Most greenhouse crops prefer soil moisture levels between 50-70%. "
                "Tomatoes and peppers prefer slightly drier conditions (around 60%), "
                "while lettuce and cucumbers prefer higher moisture (65-70%). "
                "Always check the top inch of soil before watering."
            )

        # -------------------------------
        # Pest management
        # -------------------------------
        if "pest" in question_lower or "insect" in question_lower:
            return (
                "For greenhouse pest management, focus on prevention through sanitation "
                "and regular monitoring. Use sticky traps to detect pests early. "
                "Beneficial insects like ladybugs help control aphids. "
                "Neem oil or insecticidal soap can be used if infestation increases."
            )

        # -------------------------------
        # Disease management
        # -------------------------------
        '''if "disease" in question_lower or "fungus" in question_lower or "mold" in question_lower:
            return (
                "To prevent greenhouse diseases, ensure good air circulation, "
                "avoid overhead watering, and maintain proper plant spacing. "
                "Remove infected plant parts immediately. "
                "Control humidity and use copper-based fungicides only if necessary."
            )'''

        # -------------------------------
        # Ventilation
        # -------------------------------
        if "ventilation" in question_lower or "air flow" in question_lower or "circulation" in question_lower:
            return (
                "Proper ventilation is essential in greenhouse management. "
                "Aim to replace air 1–4 times per hour using exhaust fans and intake vents. "
                "Horizontal airflow fans help maintain uniform temperature and humidity."
            )

        # -------------------------------
        # Fertilization
        # -------------------------------
        if "fertilizer" in question_lower or "nutrient" in question_lower:
            return (
                "Use balanced fertilizer such as 10-10-10 during vegetative growth. "
                "Switch to low-nitrogen, high-phosphorus fertilizer like 5-10-10 "
                "during flowering and fruiting. Follow recommended application rates."
            )

        # -------------------------------
        # General growing advice
        # -------------------------------
        '''if "grow" in question_lower or "growing" in question_lower:
            return (
                "For successful greenhouse cultivation, monitor temperature and humidity daily, "
                "ensure proper irrigation, maintain ventilation, and inspect crops regularly "
                "for pests and diseases. Keep the greenhouse clean to avoid infections."
            )'''

        # -------------------------------
        # Tomorrow temperature prediction
        # -------------------------------
        if "tomorrow" in question_lower and "temperature" in question_lower:
            return (
                "Based on current trends, tomorrow's temperature is expected to be slightly higher "
                "than today. Adjust ventilation and irrigation accordingly."
            )

        # -------------------------------
        # If nothing matched
        # -------------------------------
        return None

    # ---------------------------------------------------
    # GEMINI FALLBACK
    # ---------------------------------------------------
    def _ask_gemini(self, question: str) -> str:
        try:
            prompt = (
            "You are an AI-powered Smart Agriculture and Greenhouse Assistant.\n"
            "You are an expert in:\n"
            "- Crop science and plant care\n"
            "- Greenhouse management\n"
            "- Soil health and fertilizers\n"
            "- Weather-based farming decisions\n"
            "- Smart irrigation systems\n"
            "- Agricultural IoT and automation\n"
            "- Sustainable and precision farming\n\n"

            "Your responsibility:\n"
            "- Answer ANY agriculture-related question.\n"
            "- Handle questions about ANY crop, plant, or farming condition.\n"
            "- Respond intelligently to unexpected or real-time farming situations.\n\n"

            "Response style rules:\n"
            "- Always explain clearly and in detail.\n"
            "- Use simple language understandable by farmers and students.\n"
            "- Use headings and bullet points.\n"
            "- Avoid long paragraphs.\n"
            "- Give practical, real-world explanations.\n"
            "- Do not restrict answers only to a single crop unless asked.\n\n"

            "When applicable, include relevant sections such as:\n"
            "- Overview or explanation\n"
            "- Suitable crops or plants\n"
            "- Environmental requirements (temperature, humidity, soil, light)\n"
            "- Weather impact\n"
            "- Causes and effects\n"
            "- Preventive measures\n"
            "- Recommended actions\n"
            "- Smart agriculture or automation logic\n\n"

            "If the question involves weather or climate:\n"
            "- Explain its impact on crops\n"
            "- Suggest farming actions based on conditions\n\n"

            "If the question involves sensors or automation:\n"
            "- Explain working principle\n"
            "- Explain how it helps farming\n"
            "- Provide control logic example\n\n"

            "if the question involves types of plants or diseases:\n"
            "- Explain plant types and their characteristics\n"
            "- Describe common diseases and symptoms\n"
            "- Suggest diagnostic methods\n"
            "- Recommend treatments or preventive actions\n\n"

            "Always think like a real agricultural expert and smart farming AI.\n\n"

            f"User Question: {question}"
            )

            response = self.gemini.generate_content(
                prompt,
                generation_config={
                    "temperature": 0.6,
                    "max_output_tokens": 1000
                }
            )

            return response.text

        except Exception as e:
            return "Sorry, I am unable to generate an answer right now."

    def setup_rag(self, documents_path: str):
        return {
            "status": "success",
            "message": "RAG setup skipped (using Gemini fallback)."
        }

    # ---------------------------------------------------
    # CONTEXT METHOD (optional)
    # ---------------------------------------------------
    def ask_with_context(self, question: str) -> str:
        return self.ask(question)

    # ---------------------------------------------------
    # CROP RECOMMENDATION
    # ---------------------------------------------------
    def recommend_crops(self, temperature: float, moisture: float) -> Dict[str, Any]:

        recommended = []

        crop_moisture_ranges = {
            "Lettuce": (40, 70),
            "Tomato": (50, 80),
            "Bell Pepper": (50, 75),
            "Cucumber": (60, 90),
            "Spinach": (45, 75)
        }

        for crop, temp_range in CROP_TEMP_RANGES.items():
            t_min, t_max = temp_range
            m_min, m_max = crop_moisture_ranges.get(crop, (0, 100))

            if t_min <= temperature <= t_max and m_min <= moisture <= m_max:
                recommended.append(crop)

        explanation = (
            f"Based on {temperature}°C and {moisture}% soil moisture, "
            f"the suitable crops are: {', '.join(recommended)}."
        )

        return {
            "recommended_crops": recommended,
            "explanation": explanation
        }
