import json
import re

def normalize(text):
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s]", "", text)  # remove punctuation
    return text

def is_match(predicted, expected):
    predicted = normalize(predicted)
    expected = normalize(expected)

    return expected in predicted or predicted in expected

def evaluate(output, expected_decisions):
    try:
        data = json.loads(output)
        returned_decisions = data.get("decisions", [])

        returned_texts = [
            d["decision_text"]
            for d in returned_decisions
            if "decision_text" in d
        ]

        expected_texts = [
            d["decision_text"]
            for d in expected_decisions
        ]

        correct = 0
        for pred in returned_texts:
            for exp in expected_texts:
                if is_match(pred, exp):
                    correct += 1
                    break

        total_returned = len(returned_texts)
        total_expected = len(expected_texts)

        precision = correct / total_returned if total_returned > 0 else 1.0
        recall = correct / total_expected if total_expected > 0 else 1.0

        hallucinations = total_returned - correct

        return {
            "correct": correct,
            "returned": total_returned,
            "expected": total_expected,
            "precision": round(precision, 2),
            "recall": round(recall, 2),
            "hallucinations": hallucinations
        }

    except Exception as e:
        return {
            "error": str(e),
            "precision": 0.0,
            "recall": 0.0,
            "hallucinations": 1
        }
