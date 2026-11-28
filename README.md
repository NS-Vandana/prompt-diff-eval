# Prompt-Diff-Eval

Zero-dependency CI/CD regression gate for LLM prompts, system instructions, and structured agent outputs.

## Quickstart
- Regressed prompt suite (Exit Code 1): `python prompt_diff_eval.py eval_suites/regressed_suite.jsonl`
- Passing prompt suite (Exit Code 0): `python prompt_diff_eval.py eval_suites/passing_suite.jsonl`
