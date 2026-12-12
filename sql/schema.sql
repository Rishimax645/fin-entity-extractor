DROP TABLE IF EXISTS credit_notes;
DROP TABLE IF EXISTS payments;
DROP TABLE IF EXISTS invoices;
DROP TABLE IF EXISTS companies;

CREATE TABLE companies (
    company_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name       TEXT NOT NULL UNIQUE
);

CREATE TABLE invoices (
    invoice_no  TEXT PRIMARY KEY,
    seller_id   INTEGER NOT NULL REFERENCES companies(company_id),
    buyer_id    INTEGER NOT NULL REFERENCES companies(company_id),
    issue_date  TEXT NOT NULL,
    due_date    TEXT NOT NULL,
    amount      REAL NOT NULL CHECK (amount > 0),
    gst         REAL NOT NULL DEFAULT 0 CHECK (gst >= 0)
);

CREATE TABLE payments (
    receipt_no  TEXT PRIMARY KEY,
    invoice_no  TEXT NOT NULL REFERENCES invoices(invoice_no),
    paid_date   TEXT NOT NULL,
    amount      REAL NOT NULL CHECK (amount > 0)
);

CREATE TABLE credit_notes (
    credit_no   TEXT PRIMARY KEY,
    invoice_no  TEXT NOT NULL REFERENCES invoices(invoice_no),
    issue_date  TEXT NOT NULL,
    amount      REAL NOT NULL CHECK (amount > 0),
    reason      TEXT
);
