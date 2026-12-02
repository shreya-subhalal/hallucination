
from verification_engine import VerificationEngine


# Sample document
document = [
    "Python was created by Guido van Rossum.",
    "Python was first released in 1991.",
    "Java was developed by James Gosling.",
    "Machine learning is a branch of artificial intelligence.",
    "FAISS is used for efficient similarity search."
]


# Create verification engine
engine = VerificationEngine()


# Three test cases
test_cases = [
    {
        "claim": "Python was first released in 1991.",
        "expected": "SUPPORTED"
    },
    {
        "claim": "Python was first released in 2000.",
        "expected": "CONTRADICTED"
    },
    {
        "claim": "Python was invented on Mars.",
        "expected": "NOT ENOUGH EVIDENCE"
    }
]


# Run all test cases
for i, test in enumerate(test_cases, start=1):

    print("\n================================")
    print("TEST CASE:", i)
    print("================================")

    claim = test["claim"]

    result = engine.verify_claim(document, claim)

    print("Claim:", claim)
    print("Expected:", test["expected"])
    print("Predicted:", result["verdict"])
    print("Evidence:", result.get("evidence"))
    print(
        "Confidence:",
        result.get("combined_confidence")
    )

    if result["verdict"] == test["expected"]:
        print("TEST RESULT: PASS")
    else:
        print("TEST RESULT: CHECK")
