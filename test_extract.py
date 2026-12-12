import sys; sys.path.insert(0, "src")
from extract import to_number, to_iso, extract_all

def test_helpers():
    assert to_number("1,20,500.00") == 120500.0
    assert to_iso("12/03/2025") == "2025-03-12"

def test_extract():
    recs = extract_all("data/sample_docs.txt")
    assert len(recs) == 9
    assert recs[0]["gst"] == 8100.0 and recs[2]["gst"] == 0.0
    assert recs[0]["issuer"] == "Apex Traders Pvt Ltd"
    assert recs[2]["doc_type"] == "receipt" and recs[2]["ref_invoice"] == "INV-1001"
