from unittest.mock import patch

from app.services.teaching_companion import analyse_learning_notes


def test_rejects_empty_notes():
    result = analyse_learning_notes("")

    assert result["success"] is False
    assert result["message"] == "Please provide learning notes for analysis."


def test_rejects_whitespace_only_notes():
    result = analyse_learning_notes("   ")

    assert result["success"] is False


@patch("app.services.teaching_companion.analyse_with_gemini")
def test_analysis_includes_ai_results(mock_gemini):
    mock_gemini.return_value = {
        "topic": "Simple Electrical Circuits",
        "key_concepts": ["Battery", "Connecting wires", "Bulb"],
        "prerequisites": ["Basic understanding of electricity"],
        "possible_misconceptions": ["A switch creates electricity"],
        "practical_activities": ["Build a simple circuit"],
        "assessment_questions": ["What happens when a switch is opened?"]
    }

    notes = "A simple circuit contains a battery, wires and a bulb."

    result = analyse_learning_notes(notes)

    assert result["success"] is True
    assert result["topic"] == "Simple Electrical Circuits"
    assert "Battery" in result["key_concepts"]
    assert result["word_count"] == 10
    assert result["content"] == notes

    mock_gemini.assert_called_once_with(notes)