"""Step 1: read raw financial text and pull out entities with regular expressions."""
import re

DOC_SPLIT = re.compile(r"=== DOC (\d+) ===")
PATTERNS = {
    "invoice_no": re.compile(r"\bINV-\d+\b"),
    "receipt_no": re.compile(r"\bRCT-\d+\b"),
    "credit_no": re.compile(r"\bCRN-\d+\b"),
    "date": re.compile(r"\b\d{2}/\d{2}/\d{4}\b"),
    "amount": re.compile(r"Rs\s?([\d,]+(?:\.\d{2})?)"),
}


def split_documents(text):
    """Return a list of (doc_id, body) pairs."""
    parts = DOC_SPLIT.split(text)[1:]
    return [(int(parts[i]), parts[i + 1].strip()) for i in range(0, len(parts), 2)]


def to_number(amount_text):
    """'1,20,500.00' -> 120500.0 (works for Indian digit grouping)."""
    return float(amount_text.replace(",", ""))


def to_iso(date_text):
    """'12/03/2025' (DD/MM/YYYY) -> '2025-03-12' so SQL can sort dates."""
    d, m, y = date_text.split("/")
    return f"{y}-{m}-{d}"


def parse_document(doc_id, body):
    """Turn one document into a structured record (a dict)."""
    m = re.search(r"(?:issued by|from) (.+?) to (.+?) (?:on|dated)", body)
    issuer, recipient = (m.group(1), m.group(2)) if m else (None, None)
    dates = [to_iso(d) for d in PATTERNS["date"].findall(body)]
    amounts = [to_number(a) for a in PATTERNS["amount"].findall(body)]
    receipt = PATTERNS["receipt_no"].search(body)
    credit = PATTERNS["credit_no"].search(body)
    invoices = PATTERNS["invoice_no"].findall(body)
    if receipt:
        doc_type, doc_no = "receipt", receipt.group()
    elif credit:
        doc_type, doc_no = "credit_note", credit.group()
    else:
        doc_type, doc_no = "invoice", invoices[0]
    reason = re.search(r"for (?:a )?([a-z ]+)\.$", body) if credit else None
    return {
        "doc_id": doc_id,
        "doc_type": doc_type,
        "doc_no": doc_no,
        "ref_invoice": invoices[0] if doc_type != "invoice" else None,
        "reason": reason.group(1) if reason else None,
        "issuer": issuer,
        "recipient": recipient,
        "doc_date": dates[0] if dates else None,
        "due_date": dates[1] if len(dates) > 1 else None,
        "amount": amounts[0] if amounts else None,
        "gst": amounts[1] if len(amounts) > 1 and doc_type == "invoice" else 0.0,
    }


def extract_all(path):
    with open(path, encoding="utf-8") as f:
        return [parse_document(i, b) for i, b in split_documents(f.read())]


if __name__ == "__main__":
    for rec in extract_all("data/sample_docs.txt"):
        print(rec)
