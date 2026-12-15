def identify_topic(notes):
    """Identify a STEM topic from the learning notes."""

    topics = {
        "electricity": ["electricity", "circuit", "voltage", "current"],
        "robotics": ["robot", "robotics", "sensor", "actuator"],
        "programming": ["python", "programming", "code", "variable"],
        "electronics": ["resistor", "capacitor", "transistor", "breadboard"]
    }

    notes = notes.lower()

    for topic, keywords in topics.items():
        for keyword in keywords:
            if keyword in notes:
                return topic

    return "Topic not identified"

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

    # Identify the STEM topic.
    topic = identify_topic(notes)

    # Prepare a structured analysis report.
    report = {
        "success": True,
        "message": "Learning notes received successfully.",
        "topic": topic,
        "word_count": word_count,
        "content": notes
    }

    return report