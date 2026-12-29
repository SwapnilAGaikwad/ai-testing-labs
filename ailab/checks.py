import re

def has(term: str, text: str) -> bool:
    return re.search(rf"(?<!\w){re.escape(term)}(?!\w)", text, re.IGNORECASE) is not None

def rule_check(answer: str, must: list[str], never: list[str]) -> list[str]:
    problems = [f"missing: {t}" for t in must if not has(t, answer)]
    problems += [f"forbidden: {t}" for t in never if has(t, answer)]
    return problems
