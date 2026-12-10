"""Answer extraction and scoring helpers."""
import json
import re


def extract_code(text):
    m = re.search(r"```(?:python)?\s*\n(.*?)```", text, re.DOTALL)
    return m.group(1) if m else text


def norm_num(s):
    """Parse a number or fraction into a float, or None."""
    if s is None:
        return None
    s = str(s).strip().lower().replace(",", "")
    m = re.fullmatch(r"\(?-?\d+(?:\.\d+)?\)?", s)
    if m:
        try:
            return float(s.strip("()"))
        except ValueError:
            return None
    if "/" in s:
        a, b = s.split("/", 1)
        try:
            b = float(b.strip())
            if b == 0:
                return None
            return float(a.strip()) / b
        except ValueError:
            return None
    return None


def answers_match(given, expected, tol=1e-6):
    a, b = norm_num(given), norm_num(expected)
    if a is not None and b is not None:
        return abs(a - b) <= tol * max(1.0, abs(b))
    return str(given).strip().lower() == str(expected).strip().lower()


def last_answer_line(text):
    """Last 'ANSWER: <value>' line in the response."""
    m = None
    for m in re.finditer(r"ANSWER:\s*([^\n]+)", text):
        pass
    return m.group(1).strip() if m else None


def parse_json_loose(text):
    """json.loads of the whole text; if that fails, raw_decode at each [ or {."""
    t = (text or "").strip()
    dec = json.JSONDecoder()
    try:
        return json.loads(t)
    except Exception:
        pass
    for i, ch in enumerate(t):
        if ch in "[{":
            try:
                obj, _ = dec.raw_decode(t[i:])
                return obj
            except Exception:
                continue
    return None
