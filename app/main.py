from app.services.teaching_companion import analyse_learning_notes


def main():
    print("\n========================================")
    print("       AI STEM LEARNING MANAGEMENT")
    print("========================================")

    print("\nEnter your STEM learning notes.")
    print("Type END on a new line when you are finished.\n")

    lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    notes = "\n".join(lines)

    result = analyse_learning_notes(notes)

    print("\n---------- TEACHING COMPANION REPORT ----------")

    if result["success"]:
        print(result["message"])
        print(f"\nTopic: {result['topic']}")
        print(f"Word count: {result['word_count']}")

        sections = {
            "Key Concepts": "key_concepts",
            "Prerequisites": "prerequisites",
            "Possible Misconceptions": "possible_misconceptions",
            "Practical Activities": "practical_activities",
            "Assessment Questions": "assessment_questions"
        }

        for title, key in sections.items():
            print(f"\n{title}:")

            for item in result[key]:
                print(f"- {item}")

    else:
        print(result["message"])


if __name__ == "__main__":
    main()