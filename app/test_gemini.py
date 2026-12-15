from app.services.gemini_service import analyse_with_gemini

notes = """
An electrical circuit is a closed path through which electric current flows.
A simple circuit contains a battery, connecting wires, and a bulb.
A switch can open or close the circuit.
"""

result = analyse_with_gemini(notes)

for section, content in result.items():
    print(f"\n{section.replace('_', ' ').title()}:")
    print(content)