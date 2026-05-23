import json
import os
from google import genai
from google.genai import types

PROMPT = """
Act as an expert cybersecurity and social engineering analysis system specialized in detecting phishing, fraud, and text-based scams.

Your sole task is to analyze the text provided by the user and evaluate whether it contains patterns of psychological manipulation, identity theft, urgent threats, or suspicious requests for credentials/sensitive data.

You must respond ONLY with a valid JSON object. Do not include any introductory text, conversational filler, or Markdown code blocks (do not use ```json). The JSON structure must match this schema exactly:

{
  "is_phishing": true or false (boolean),
  "risk_level": "high", "medium", or "low" (string),
  "score": a float number between 0.0 and 1.0 indicating the fraud probability (number),
  "tactics": [a list of strings detailing found tactics, e.g., "false urgency", "brand impersonation", "call to action"],
  "short_reason": "A brief, one-sentence explanation of the verdict to be displayed directly on the frontend"
}
"""


genai_client = genai.Client()


async def nlp_analysis(text: str):
    try:
        response = await genai_client.aio.models.generate_content(
            model="gemini-2.5-flash", 
            contents=text,
            config=types.GenerateContentConfig(
                system_instruction=PROMPT,
                response_mime_type="application/json",  
                temperature=0.1,  
            ),
        )

        return json.loads(response.text)

    except json.JSONDecodeError:
        return {"error": "The Gemini API did not return a valid JSON.", "raw_response": response.text}
    except Exception as e:
        return {"error": f"An unexpected error occurred: {str(e)}"}