# TaxWhiz (India)


AI‑powered Indian tax document analyzer: parse Form 16, bank statements, and rent receipts to auto‑compute deductions (80C/80D/HRA/80TTA) and generate a ready‑to‑file summary.


## Features
- 📄 **Form 16 parsing**: employer, PAN, gross salary, exemptions, TDS
- 🏦 **Bank statements** (CSV/PDF): interest income, aggregate deposits, flags
- 🧾 **Rent receipts** (image/PDF): monthly rent, landlord, periods; **HRA** calc
- 📜 **Rules engine**: India‑specific limits & slabs configurable via YAML
- 🧮 **Summary**: JSON/CSV + printable PDF report
- 🖥️ **UI**: Streamlit single‑file app for quick use; or import as a Python lib


## Quickstart
```bash
# 1) clone
git clone https://github.com/<your-username>/taxwhiz-india.git
cd taxwhiz-india


# 2) create env
python -m venv .venv && . .venv/Scripts/activate # on Windows
# source .venv/bin/activate # on macOS/Linux


# 3) install deps
pip install -r requirements.txt


# 4) run UI
streamlit run app/streamlit_app.py