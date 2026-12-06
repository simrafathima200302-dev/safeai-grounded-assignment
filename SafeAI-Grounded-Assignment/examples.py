"""Three small examples that demonstrate the three possible labels."""

from grounded import check_answer


REFERENCE = "Mira owns a blue bicycle. She rides it to work."

EXAMPLES = [
    {
        "name": "Supported",
        "answer": "Mira owns a blue bicycle.",
        "expected": "Supported",
    },
    {
        "name": "Unsupported",
        "answer": "Jupiter has purple rings.",
        "expected": "Unsupported",
    },
    {
        "name": "Partially supported",
        "answer": "Mira owns a red bicycle.",
        "expected": "Partially supported",
    },
]


if __name__ == "__main__":
    for example in EXAMPLES:
        result = check_answer(REFERENCE, example["answer"])
        label = result[0]["label"]
        print(f"{example['name']}: {example['answer']} -> {label}")
