from __future__ import annotations
import pdfplumber
import re
from typing import Optional
from ..types import Form16
from ..utils import clean_money, find_pan


EMPLOYER_RE = re.compile(r"Employer\s*Name\s*:?\s*(.+)")
EMPLOYEE_RE = re.compile(r"Name\s*of\s*Employee\s*:?\s*(.+)")
FY_RE = re.compile(r"Financial\s*Year\s*:?\s*([0-9]{4}-[0-9]{2})")
GROSS_RE = re.compile(r"Gross\s*Salary\s*:?\s*([0-9,]+)")
EXEMPT_RE = re.compile(r"Exemptions?\s*under\s*Section\s*10\s*:?\s*([0-9,]+)")
TDS_RE = re.compile(r"Total\s*TDS\s*deducted\s*:?\s*([0-9,]+)")
INV80C_RE = re.compile(r"Section\s*80C\s*Investments?\s*:?\s*([0-9,]+)")




def extract_text(path: str) -> str:
text = []
with pdfplumber.open(path) as pdf:
for page in pdf.pages:
text.append(page.extract_text() or "")
return "\n".join(text)




def parse_form16(path: str) -> Form16:
text = extract_text(path)
pan = find_pan(text)


def grab(rex: re.Pattern[str]) -> Optional[str]:
m = rex.search(text)
return m.group(1).strip() if m else None


return Form16(
pan=pan,
employer=grab(EMPLOYER_RE),
employee=grab(EMPLOYEE_RE),
financial_year=grab(FY_RE),
gross_salary=clean_money(grab(GROSS_RE) or 0),
exemptions=clean_money(grab(EXEMPT_RE) or 0),
tds=clean_money(grab(TDS_RE) or 0),
section_80c_investments=clean_money(grab(INV80C_RE) or 0),
)