from app.services.teaching_companion import analyse_learning_notes, identify_topic

def test_accepts_learning_notes():
    notes = "Introduction to electricity and circuits"

    result = analyse_learning_notes(notes)

    assert result["success"] is True
    assert result["word_count"] == 5
    assert result["content"] == notes
    assert result["topic"] == "electricity"

def test_rejects_empty_notes():
    result = analyse_learning_notes("")

    assert result["success"] is False
    assert result["message"] == "Please provide learning notes for analysis."


def test_rejects_whitespace_only_notes():
    result = analyse_learning_notes("   ")

    assert result["success"] is False

def test_identifies_electricity_topic():
    notes = "A simple circuit contains a power source and wires."

    result = identify_topic(notes)

    assert result == "electricity"