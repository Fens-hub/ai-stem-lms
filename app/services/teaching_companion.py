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


def extract_key_concepts(notes):
    """Extract recognised concepts from learning notes."""

    concepts = [
        "power source",
        "connecting wires",
        "electrical circuit",
        "closed circuit",
        "open circuit",
        "voltage",
        "current",
        "resistor",
        "sensor",
        "actuator",
        "variable",
        "programming"
    ]

    notes = notes.lower()

    return [
        concept for concept in concepts
        if concept in notes
    ]


def identify_prerequisites(topic):
    """Suggest prerequisite knowledge for a STEM topic."""

    prerequisites = {
        "electricity": [
            "Basic understanding of atoms",
            "Conductors and insulators",
            "Basic energy concepts"
        ],
        "robotics": [
            "Basic programming concepts",
            "Understanding of sensors",
            "Basic electronics"
        ],
        "programming": [
            "Basic logical thinking",
            "Understanding of instructions",
            "Basic mathematical concepts"
        ],
        "electronics": [
            "Basic electricity concepts",
            "Understanding of electrical components",
            "Basic circuit knowledge"
        ]
    }

    return prerequisites.get(topic, [])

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

    # Extract key concepts.
    key_concepts = extract_key_concepts(notes)

    # Identify suggested prerequisites.
    prerequisites = identify_prerequisites(topic)

    # Prepare a structured analysis report.
    report = {
        "success": True,
        "message": "Learning notes received successfully.",
        "topic": topic,
        "word_count": word_count,
        "key_concepts": key_concepts,
        "prerequisites": prerequisites,
        "content": notes
    }

    return report