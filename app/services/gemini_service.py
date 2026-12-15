from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field


# Define the structure of the AI analysis.
class TeachingAnalysis(BaseModel):
    topic: str = Field(description="The main STEM topic.")
    key_concepts: list[str] = Field(
        description="Important concepts found in the notes."
    )
    prerequisites: list[str] = Field(
        description="Knowledge learners should have beforehand."
    )
    possible_misconceptions: list[str] = Field(
        description="Possible misunderstandings learners may have."
    )
    practical_activities: list[str] = Field(
        description="Suggested hands-on STEM activities."
    )
    assessment_questions: list[str] = Field(
        description="Questions to check learner understanding."
    )


def analyse_with_gemini(notes):
    """Send educator notes to Gemini for educational analysis."""

    load_dotenv()

    client = genai.Client()

    prompt = f"""
    You are an AI STEM teaching companion.

    Analyse the following learning notes submitted by an educator.

    Identify the main STEM topic, key concepts, prerequisite knowledge,
    possible learner misconceptions, practical activities and assessment
    questions.

    Base your analysis on the submitted notes.
    Do not invent information that is not supported by the notes.
    Clearly distinguish reasonable educational suggestions from facts.
    Make activities practical and appropriate for STEM learning.

    EDUCATOR NOTES:
    {notes}
    """

    try:
        response = client.interactions.create(
            model="gemini-3.8-flash",
            input=prompt,
            response_format={
                "type": "text",
                "mime_type": "application/json",
                "schema": TeachingAnalysis.model_json_schema()
            }
        )

        analysis = TeachingAnalysis.model_validate_json(
            response.output_text
        )

        return analysis.model_dump()

    finally:
        client.close()
