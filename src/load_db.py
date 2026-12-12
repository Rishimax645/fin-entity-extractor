"""Step 2: save the extracted records into a SQLite database."""
import sqlite3
from extract import extract_all

DB = "finance.db"


def build(db_path=DB, src="data/sample_docs.txt"):
    con = sqlite3.connect(db_path)
    with open("sql/schema.sql", encoding="utf-8") as f:
        con.executescript(f.read())
    records = extract_all(src)
    companies = sorted({r["issuer"] for r in records} | {r["recipient"] for r in records})
    con.executemany("INSERT INTO companies(name) VALUES (?)", [(c,) for c in companies])
    ids = dict(con.execute("SELECT name, company_id FROM companies"))
    for r in records:
        if r["doc_type"] == "invoice":
            con.execute(
                "INSERT INTO invoices VALUES (?,?,?,?,?,?,?)",
                (r["doc_no"], ids[r["issuer"]], ids[r["recipient"]], r["doc_date"], r["due_date"], r["amount"], r["gst"]))
    for r in records:
        if r["doc_type"] == "receipt":
            con.execute("INSERT INTO payments VALUES (?,?,?,?)",
                        (r["doc_no"], r["ref_invoice"], r["doc_date"], r["amount"]))
    for r in records:
        if r["doc_type"] == "credit_note":
            con.execute("INSERT INTO credit_notes VALUES (?,?,?,?,?)",
                        (r["doc_no"], r["ref_invoice"], r["doc_date"], r["amount"], r["reason"]))
    con.commit()
    return con


if __name__ == "__main__":
    build()
    print(f"Database written to {DB}")
