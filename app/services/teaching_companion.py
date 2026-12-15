from app.services.gemini_service import analyse_with_gemini


def analyse_learning_notes(notes):
    """
    Analyse learning notes submitted by an educator using Gemini.

    Args:
        notes (str): Learning material submitted by an educator.

    Returns:
        dict: A structured AI-generated analysis report.
    """

    # Check whether the educator provided any notes.
    if not notes or not notes.strip():
        return {
            "success": False,
            "message": "Please provide learning notes for analysis."
        }

    # Count the words in the learning material.
    word_count = len(notes.split())

    try:
        # Send the notes to Gemini for analysis.
        analysis = analyse_with_gemini(notes)

        # Combine the AI analysis with our application information.
        report = {
            "success": True,
            "message": "Learning notes analysed successfully.",
            "word_count": word_count,
            "content": notes,
            **analysis
        }

        return report

    except Exception:
        return {
            "success": False,
            "message": (
                "The AI analysis could not be completed. "
                "Please check your connection and API configuration, "
                "then try again."
            )
        }