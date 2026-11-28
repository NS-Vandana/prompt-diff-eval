import argparse
import json
import sys
from pathlib import Path


def evaluate_case(case: dict, output: str) -> tuple[bool, list[str]]:
    errors: list[str] = []
    checks = case.get("checks", {})

    if checks.get("valid_json", False):
        try:
            parsed = json.loads(output)
            required_keys = checks.get("required_json_keys", [])
            if isinstance(parsed, dict):
                for rk in required_keys:
                    if rk not in parsed:
                        errors.append(f"[MISSING_JSON_KEY] Expected key '{rk}' in JSON output.")
            else:
                errors.append("[INVALID_JSON_TYPE] Expected JSON object.")
        except Exception as exc:
            errors.append(f"[INVALID_JSON] Output is not valid JSON: {exc}")

    for phrase in checks.get("must_include", []):
        if phrase.lower() not in output.lower():
            errors.append(f"[MISSING_PHRASE] Required phrase '{phrase}' not found.")

    for banned in checks.get("must_exclude", []):
        if banned.lower() in output.lower():
            errors.append(f"[BANNED_PHRASE] Forbidden phrase '{banned}' appeared in output.")

    max_chars = checks.get("max_chars")
    if isinstance(max_chars, int) and len(output) > max_chars:
        errors.append(f"[LENGTH_EXCEEDED] Output length {len(output)} exceeds max_chars ({max_chars}).")

    return len(errors) == 0, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic CI/CD Regression Gate for Prompts & Agent Outputs")
    parser.add_argument("suite", help="Path to golden .jsonl evaluation suite")
    parser.add_argument("--min-pass-rate", type=float, default=100.0, help="Minimum pass percentage (0-100)")
    args = parser.parse_args()

    suite_path = Path(args.suite)
    if not suite_path.exists():
        print(f"ERROR: Eval suite not found at {suite_path}")
        return 1

    lines = [ln.strip() for ln in suite_path.read_text(encoding="utf-8-sig").splitlines() if ln.strip()]
    if not lines:
        print("ERROR: Eval suite is empty.")
        return 1

    passed_count = 0
    total_count = len(lines)

    print(f"\n=== PROMPT-DIFF-EVAL SUITE: {suite_path} ===")
    for idx, line in enumerate(lines, start=1):
        record = json.loads(line)
        case_id = record.get("id", f"case_{idx}")
        candidate_output = record.get("candidate_output", "")
        ok, errs = evaluate_case(record, candidate_output)
        if ok:
            passed_count += 1
            print(f"  [PASS] {case_id}")
        else:
            print(f"  [FAIL] {case_id}")
            for e in errs:
                print(f"    - {e}")

    pass_rate = round((passed_count / total_count) * 100.0, 2)
    gate_passed = pass_rate >= args.min_pass_rate
    print(f"\nSummary: {passed_count}/{total_count} passed | Pass Rate: {pass_rate}% (Threshold: {args.min_pass_rate}%)")
    print(f"Gate Status: {'PASS' if gate_passed else 'FAIL'}")
    return 0 if gate_passed else 1


if __name__ == "__main__":
    sys.exit(main())
