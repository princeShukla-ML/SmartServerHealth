import os
import requests

def get_ai_analysis(metrics, status):
    key = os.getenv("GEMINI_API_KEY")

    if not key:
        return {
            "summary": "AI service is unavailable.",
            "recommendation": "Check system metrics manually."
        }

    prompt = f"""
    System metrics: {metrics}
    Status: {status}

    Give a short summary and one recommendation.
    Return only two lines:
    Summary: ...
    Recommendation: ...
    """

    try:
        url = (
            "https://generativelanguage.googleapis.com/"
            "v1beta/models/gemini-2.5-flash:generateContent"
        )

        response = requests.post(
            url,
            params={"key": key},
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=15
        )

        response.raise_for_status()

        text = response.json()["candidates"][0]["content"]["parts"][0]["text"]

        lines = text.splitlines()

        summary = lines[0] if lines else "No summary."
        recommendation = lines[1] if len(lines) > 1 else "No recommendation."

        return {
            "summary": summary,
            "recommendation": recommendation
        }

    except Exception:
        return {
            "summary": "AI analysis could not be generated.",
            "recommendation": "Check your system metrics manually."
        }