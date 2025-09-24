import streamlit as st
import tempfile
from pathlib import Path
from taxwhiz.parsers import parse_form16, parse_bank, parse_rent
from taxwhiz.summarizer import build_summary, save_json, save_pdf
from taxwhiz.types import Form16, BankSummary, RentInfo


st.set_page_config(page_title="TaxWhiz (India)", layout="wide")
st.title("TaxWhiz 🇮🇳 – Indian Tax Document Analyzer")


col1, col2 = st.columns(2)


with col1:
st.header("Uploads")
form16_file = st.file_uploader("Form 16 (PDF)", type=["pdf"])
bank_file = st.file_uploader("Bank Statement (CSV)", type=["csv"])
rent_file = st.file_uploader("Rent Receipt (Image)", type=["png", "jpg", "jpeg"])


with col2:
st.header("HRA/Basic Inputs (optional)")
basic_da = st.number_input("Annual Basic+DA (₹)", min_value=0.0, value=0.0, step=1000.0)
hra_received = st.number_input("Annual HRA received (₹)", min_value=0.0, value=0.0, step=1000.0)


if st.button("Analyze"):
with st.spinner("Parsing documents and computing deductions..."):
tmpdir = Path(tempfile.mkdtemp())
form = Form16()
bank = BankSummary()
rent = RentInfo()


if form16_file:
p = tmpdir / "form16.pdf"
p.write_bytes(form16_file.read())
form = parse_form16(str(p))
if bank_file:
p = tmpdir / "bank.csv"
p.write_bytes(bank_file.read())
bank = parse_bank(str(p))
if rent_file:
p = tmpdir / "rent.jpg"
p.write_bytes(rent_file.read())
rent = parse_rent(str(p))


summary = build_summary(form, bank, rent, basic_da=basic_da, hra_received=hra_received)


st.subheader("Results")
st.json(summary.as_dict())


out_json = tmpdir / "taxwhiz_summary.json"
out_pdf = tmpdir / "taxwhiz_report.pdf"
save_json(summary, str(out_json))
save_pdf(summary, str(out_pdf))


st.download_button("⬇️ Download JSON", out_json.read_bytes(), file_name="taxwhiz_summary.json")
st.download_button("⬇️ Download PDF Report", out_pdf.read_bytes(), file_name="taxwhiz_report.pdf")


st.markdown("\n---\nBuilt with ❤️ for Indian taxpayers.")