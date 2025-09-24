import re
from typing import Optional


PAN_RE = re.compile(r"[A-Z]{5}[0-9]{4}[A-Z]")


def find_pan(text: str) -> Optional[str]:
m = PAN_RE.search(text.replace(" ", ""))
return m.group(0) if m else None


def clean_money(x) -> float:
try:
s = str(x).replace(",", "").strip()
return float(s)
except Exception:
return 0.0