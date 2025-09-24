from __future__ import annotations
import json
from typing import Optional
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from .types import Form16, BankSummary, RentInfo, Summary
from .rules import compute_deductions


def build_summary(
    form: Form16,
    bank: BankSummary,
    rent: RentInfo,
    *,
    basic_da: float = 0.0,
    hra_received: float = 0.0,
    rules_path: str = "data/rules/fy_default.yaml"
) -> Summary:
    deductions = compute_deductions(
        form,
        bank,
        rent,
        basic_da=basic_da,
        hra_received=hra_received,
        rules_path=rules_path,
    )
    gross_income = float(form.gross_salary or 0.0)
    exemptions = float(form.exemptions or 0.0)
    tds = float(form.tds or 0.0)

    taxable_income = max(0.0, gross_income - exemptions - sum(deductions.values()))
    notes = [f"PAN: {form.pan}", f"Employer: {form.employer}"]

    return Summary(gross_income, exemptions, deductions, taxable_income, tds, notes)


def save_json(summary: Summary, path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(summary.as_dict(), f, indent=2)


def save_pdf(summary: Summary, path: str) -> None:
    c = canvas.Canvas(path, pagesize=A4)
    width, height = A4
    x, y = 2 * cm, height - 2 * cm

    c.setFont("Helvetica-Bold", 16)
    c.drawString(x, y, "TaxWhiz Summary Report")
    y -= 1 * cm

    c.setFont("Helvetica", 11)
    for line in [
        f"Gross Income: ₹{summary.gross_income:,.2f}",
        f"Exemptions: ₹{summary.exemptions:,.2f}",
        f"Deductions: {summary.deductions}",
        f"Taxable Income: ₹{summary.taxable_income:,.2f}",
        f"TDS: ₹{summary.tds:,.2f}",
    ]:
        c.drawString(x, y, line)
        y -= 0.8 * cm

    if summary.notes:
        y -= 0.2 * cm
        c.setFont("Helvetica-Oblique", 10)
        for n in summary.notes:
            c.drawString(x, y, f"Note: {n}")
            y -= 0.6 * cm

    c.showPage()
    c.save()
