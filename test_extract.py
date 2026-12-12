import sys; sys.path.insert(0, "src")
from extract import to_number, to_iso, extract_all

def test_helpers():
    assert to_number("1,20,500.00") == 120500.0
    assert to_iso("12/03/2025") == "2025-03-12"

def test_extract():
    recs = extract_all("data/sample_docs.txt")
    assert len(recs) == 11
    assert recs[0]["gst"] == 8100.0 and recs[2]["gst"] == 0.0
    assert recs[0]["issuer"] == "Apex Traders Pvt Ltd"
    assert recs[2]["doc_type"] == "receipt" and recs[2]["ref_invoice"] == "INV-1001"

def test_credit_note():
    rec = [r for r in extract_all("data/sample_docs.txt") if r["doc_type"] == "credit_note"][0]
    assert rec["doc_no"] == "CRN-3001" and rec["ref_invoice"] == "INV-1003"
    assert rec["amount"] == 8250.5 and rec["reason"] == "returned goods"

def test_export(tmp_path):
    import csv, sqlite3
    from load_db import build
    from export_report import export
    out = export(build(str(tmp_path / "t.db")), str(tmp_path / "r.csv"))
    rows = list(csv.reader(open(out)))
    assert rows[0] == ["invoice_no", "amount", "paid", "credited", "balance"]
    assert len(rows) == 7
