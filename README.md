# 🧪 Prompt-Diff-Eval

**Zero-dependency CI/CD regression gate for LLM prompts, system instructions (`CLAUDE.md`), and structured agent outputs.**

## Why It Exists
Editing a system prompt, agent skill (`SKILL.md`), or structured output instruction to fix one edge case frequently introduces silent regressions—breaking strict JSON schemas, leaking conversational filler (`"Sure! Here is..."`), or exceeding latency/character budgets. Heavy enterprise evaluation frameworks add unnecessary bloat to lightweight repositories.

`prompt-diff-eval` runs golden `.jsonl` evaluation suites deterministically in milliseconds with **zero external dependencies**, calculating pass-rate percentages against a configurable `--min-pass-rate` threshold and failing pull requests (`Exit Code 1`) on regression.

## Core Guardrails
- **Strict JSON Schema & Key Validation:** Verifies that agent outputs parse as valid JSON objects containing all `required_json_keys`.
- **Deterministic Phrase Assertions:** Enforces `must_include` domain keywords and blocks `must_exclude` conversational filler or forbidden phrases.
- **Token & Length Budget Enforcement:** Flags outputs exceeding `max_chars` limits to prevent context bloat and SLA breaches.
- **Configurable CI Pass-Rate Gate:** Supports strict `100%` release gates or custom pass-rate thresholds (`--min-pass-rate 95.0`) in GitHub Actions.
- **Agent-Ready (`SKILL.md`):** Includes a drop-in `SKILL.md` manifest so coding agents self-verify prompt updates before committing.

## Quickstart
```bash
# Run against a regressed prompt suite (Fails at 50.0% Pass Rate, Exit Code 1)
python prompt_diff_eval.py eval_suites/regressed_suite.jsonl --min-pass-rate 100

# Run against a passing golden suite (Passes at 100.0% Pass Rate, Exit Code 0)
python prompt_diff_eval.py eval_suites/passing_suite.jsonl --min-pass-rate 100
