from __future__ import annotations
import pandas as pd
from typing import Union
from ..types import BankSummary
from ..utils import clean_money


# Expect CSV columns like: Date, Narration, Debit, Credit, Balance




def parse_bank(path: Union[str, bytes]) -> BankSummary:
df = pd.read_csv(path)
# Basic heuristics: interest often marked as 'INT', 'Interest', etc.
narr = df.get("Narration", pd.Series([""]*len(df))).astype(str).str.lower()
credit = df.get("Credit")
debit = df.get("Debit")


savings_interest = 0.0
if credit is not None:
mask = narr.str.contains("interest|int\b|sb int")
savings_interest = float(credit[mask].fillna(0).sum())


deposits_total = float((credit.fillna(0) if credit is not None else 0).sum())


return BankSummary(
interest_income=savings_interest, # simplistic: treat as savings interest
savings_interest=savings_interest,
deposits_total=deposits_total,
)