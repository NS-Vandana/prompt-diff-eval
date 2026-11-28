---
name: prompt-diff-eval
description: Deterministic CI/CD regression gate for LLM prompts, system instructions, and structured agent outputs using golden JSONL test suites.
---
# Prompt-Diff-Eval Regression Gate
Run `python prompt_diff_eval.py eval_suites/passing_suite.jsonl --min-pass-rate 100` whenever modifying system prompts, CLAUDE.md files, or agent output parsers. Exit 0 = safe to merge; Exit 1 = regression detected.
