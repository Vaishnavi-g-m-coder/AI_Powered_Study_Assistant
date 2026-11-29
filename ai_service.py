import os
import json
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors


# Load API key from the project's .env file
env_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(env_path)

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "Gemini API key not found. Please check your .env file."
    )


# Initialize Gemini client
client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


# Common function to communicate with Gemini
def generate_response(prompt):

    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response.")

            return response.text

        except errors.ServerError as e:

            if attempt == 2:
                raise RuntimeError(
                    "Gemini server is temporarily unavailable. "
                    "Please try again later."
                ) from e

            time.sleep(2 ** (attempt + 1))


# Generate study summary
def generate_summary(text):

    prompt = f"""
    You are an educational assistant.

    Summarize the following study material in simple English.

    Requirements:
    1. Include all important concepts.
    2. Use clear and simple sentences.
    3. Organize the summary into bullet points.
    4. Do not add information outside the original text.

    Study Material:
    {text}
    """

    return generate_response(prompt)


# Extract important keywords
def extract_keywords(text):

    prompt = f"""
    Extract the 10 most important keywords from the
    following educational material.

    Requirements:
    1. Return only the keywords.
    2. Separate keywords using commas.
    3. Avoid duplicate keywords.
    4. Select meaningful technical or subject-related terms.

    Study Material:
    {text}
    """

    return generate_response(prompt)


# Generate multiple-choice quiz
def generate_quiz(text, num_questions=5):

    prompt = f"""
    Generate exactly {num_questions} multiple-choice questions
    based only on the following educational material.

    Each question must have:
    1. A clear question.
    2. Four answer options.
    3. One correct answer.
    4. A short explanation.

    Return valid JSON in this structure:

    {{
        "questions": [
            {{
                "question": "Question text",
                "options": [
                    "Option A",
                    "Option B",
                    "Option C",
                    "Option D"
                ],
                "correct_answer": "Option A",
                "explanation": "Explanation"
            }}
        ]
    }}

    Study Material:
    {text}
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.3
        )
    )

    if not response.text:
        raise ValueError("Gemini returned an empty quiz response.")

    quiz_data = json.loads(response.text)

    if "questions" not in quiz_data:
        raise ValueError("Questions field is missing.")

    if len(quiz_data["questions"]) != num_questions:
        raise ValueError("Incorrect number of questions generated.")

    for question in quiz_data["questions"]:

        if len(question["options"]) != 4:
            raise ValueError("Each question must have four options.")

        if question["correct_answer"] not in question["options"]:
            raise ValueError("Correct answer is not among the options.")

    return quiz_data