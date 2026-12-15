# Import the notes analysis function from our service.
from app.services.teaching_companion import analyse_learning_notes


def main():
    print("\n========================================")
    print("       AI STEM LEARNING MANAGEMENT")
    print("========================================")

    # Ask the educator to enter their learning notes.
    print("\nEnter your STEM learning notes.")
    print("Type END on a new line when you are finished.\n")

    lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    notes = "\n".join(lines)

    # Send the notes to the Teaching Companion.
    result = analyse_learning_notes(notes)

    # Display the analysis report.
    print("\n---------- ANALYSIS REPORT ----------")

    if result["success"]:
        print(result["message"])
        print(f"Identified topic: {result['topic']}")
        print(f"Word count: {result['word_count']}")
        print("\nKey Concepts:")
        for concept in result["key_concepts"]:
            print(f"- {concept}")

        print("\nSuggested Prerequisites:")
        for prerequisite in result["prerequisites"]:
            print(f"- {prerequisite}")
        print(f"Submitted content: {result['content']}")
    else:
        print(result["message"])
        


if __name__ == "__main__":
    main()