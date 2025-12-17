# Board Decisions Extraction – Prompt Engineering Experiment

## Overview

This project demonstrates **prompt engineering best practices** for extracting explicit board decisions from textual board meeting notes. It is designed as a **scientific experiment**, following the principles used at Board Intelligence:

- Treating prompts as **testable artifacts**  
- Iterative **prompt improvement**  
- **Structured output** and hallucination prevention  
- **Automated evaluation** using precision, recall, and hallucination metrics  

The goal is to design prompts that reliably extract **formal decisions** while minimizing incorrect or inferred outputs.

---

## Project Structure

Prompt-engineering/
├─ data/
│ └─ test_cases.json 
├─ prompts/
│ └─ prompts.py # Three prompt versions (V1, V2, V3)
├─ main.py # LLM runner & test loop
├─ evaluator.py # Metric calculation: precision, recall, hallucinations
├─ .env # API key for OpenAI
└─ README.md


---

## Test Cases

- Stored in `data/test_cases.json`  
- Include **simple decisions**, **multiple decisions**, **no decisions**, and **ambiguous discussion**  
- Each case has:
  - `text`: Board note snippet  
  - `expected_decisions`: List of expected formal decisions  

**Purpose:** This fixed test set allows **objective measurement of prompt performance**.

---

## Prompt Versions

| Version | Description | Key Observations |
|---------|-------------|----------------|
| **V1**  | Simple: `"Extract board decisions from the text."` | Often fails JSON parsing; high hallucination risk |
| **V2**  | Adds role & asks for JSON | Partial improvement; still inconsistent outputs |
| **V3**  | BI-style structured prompt: role, task, constraints, output format, validation | ✅ Consistently accurate, no hallucinations, testable |

**Key learning:** Structured prompts with explicit constraints and output specifications **dramatically improve reliability**.

---

## Automation & Evaluation

- **LLM Runner:** `run_prompt(prompt, text)` uses OpenAI API to generate output  
- **Evaluator:** Compares model output against expected decisions using:
  - **Precision** = correct / returned  
  - **Recall** = correct / expected  
  - **Hallucinations** = returned - correct (false extra outputs)  
- **Test Loop:** Iterates over all prompts and test cases, storing metrics for analysis  

**Example output:**

```json
{
  "v3": [
    {"correct":1, "returned":1, "expected":1, "precision":1.0, "recall":1.0, "hallucinations":0},
    {"correct":0, "returned":0, "expected":0, "precision":1.0, "recall":1.0, "hallucinations":0},
    {"correct":2, "returned":2, "expected":2, "precision":1.0, "recall":1.0, "hallucinations":0}
  ]
}
```
---

## **Insights from the Experiment**
1. Structured prompts prevent hallucinations
2. Iteration matters: V1 → V2 → V3 shows measurable improvements
3. Metrics are crucial: Precision and recall guide decisions on prompt changes
4. Automation mindset: All outputs are evaluated programmatically to allow systematic A/B testing
5. Edge cases matter: Empty decisions, multiple decisions, and ambiguous suggestions test prompt robustness

