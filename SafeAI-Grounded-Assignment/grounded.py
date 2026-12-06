"""A small, standard-library-only reference and answer checker."""

import re

SUPPORTED = "Supported"
UNSUPPORTED = "Unsupported"
PARTIALLY_SUPPORTED = "Partially supported"


def split_into_claims(answer):
    """Split an answer into sentence-like claims at . ! or ? marks."""
    # Splitting after sentence punctuation is a simple starting point. It will
    # not handle every abbreviation or complicated sentence perfectly.
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", answer.strip()) if part.strip()]


def words_in(text):
    """Return lowercase words, ignoring punctuation and capitalization."""
    return set(re.findall(r"\b\w+\b", text.lower()))


def label_claim(reference, claim):
    """Label one claim by checking which of its words occur in the reference."""
    claim_words = words_in(claim)

    # There is nothing to check in a blank claim, so treat it as unsupported.
    if not claim_words:
        return UNSUPPORTED

    reference_words = words_in(reference)
    matching_words = claim_words & reference_words

    if matching_words == claim_words:
        return SUPPORTED
    if not matching_words:
        return UNSUPPORTED
    return PARTIALLY_SUPPORTED


def check_answer(reference, answer):
    """Return each sentence-like claim in the answer with its label."""
    return [
        {"claim": claim, "label": label_claim(reference, claim)}
        for claim in split_into_claims(answer)
    ]


def main():
    """Prompt for text and print the label for each answer claim."""
    reference = input("Enter the reference text: ")
    answer = input("Enter the answer to check: ")

    results = check_answer(reference, answer)
    if not results:
        print("No claims found in the answer.")
        return

    for result in results:
        print(f"{result['claim']} -> {result['label']}")


if __name__ == "__main__":
    main()
