import json
from prompts.prompts import PROMPT_V1, PROMPT_V2, PROMPT_V3
from evaluator import evaluate
from llm_runner import run_prompt

PROMPTS = {
    "v1": PROMPT_V1,
    "v2": PROMPT_V2,
    "v3": PROMPT_V3
}

with open("data/test_cases.json") as f:
    test_cases = json.load(f)

results = {}

for version, prompt in PROMPTS.items():
    print(f"\nRunning tests for {version}")
    results[version] = []

    for case in test_cases:
        output = run_prompt(prompt, case["text"])
        score = evaluate(output, case["expected_decisions"])

        results[version].append(score)

        print(f"Case {case['id']} → {score}")

print("\nFinal Results:")
print(json.dumps(results, indent=2))
