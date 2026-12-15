from app.services.teaching_companion import (
    analyse_learning_notes,
    identify_topic,
    extract_key_concepts,
    identify_prerequisites
)

def test_extracts_key_concepts():
    notes = "A closed circuit contains a power source and connecting wires."

    result = extract_key_concepts(notes)

    assert "closed circuit" in result
    assert "power source" in result
    assert "connecting wires" in result


def test_identifies_electricity_prerequisites():
    result = identify_prerequisites("electricity")

    assert "Basic understanding of atoms" in result
    assert "Conductors and insulators" in result


def test_analysis_includes_concepts_and_prerequisites():
    notes = "A closed circuit contains a power source and connecting wires."

    result = analyse_learning_notes(notes)

    assert result["topic"] == "electricity"
    assert "closed circuit" in result["key_concepts"]
    assert len(result["prerequisites"]) > 0
    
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