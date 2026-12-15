def analyse_learning_notes(notes):
    """
    Analyse learning notes provided by an educator.

    Args:
        notes (str): Learning material submitted by an educator.

    Returns:
        dict: A structured report about the submitted notes.
    """

    # Check whether the educator provided any notes.
    if not notes or not notes.strip():
        return {
            "success": False,
            "message": "Please provide learning notes for analysis."
        }

    # Count the words in the learning material.
    words = notes.split()
    word_count = len(words)

    # Prepare a structured analysis report.
    report = {
        "success": True,
        "message": "Learning notes received successfully.",
        "word_count": word_count,
        "content": notes
    }

    return report