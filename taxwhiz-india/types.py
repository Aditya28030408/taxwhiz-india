from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any


@dataclass
class Form16:
pan: Optional[str] = None
employer: Optional[str] = None
employee: Optional[str] = None
financial_year: Optional[str] = None
gross_salary: float = 0.0
exemptions: float = 0.0
tds: float = 0.0
section_80c_investments: float = 0.0


@dataclass
class BankSummary:
interest_income: float = 0.0
savings_interest: float = 0.0
deposits_total: float = 0.0


@dataclass
class RentInfo:
monthly_rent: float = 0.0
months_paid: int = 0
landlord: Optional[str] = None
city: Optional[str] = None


@dataclass
class Summary:
gross_income: float
exemptions: float
deductions: Dict[str, float]
taxable_income: float
tds: float
notes: List[str] = field(default_factory=list)


def as_dict(self) -> Dict[str, Any]:
return {
"gross_income": self.gross_income,
"exemptions": self.exemptions,
"deductions": self.deductions,
"taxable_income": self.taxable_income,
"tds": self.tds,
"notes": self.notes,
}