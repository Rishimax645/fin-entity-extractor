# Financial Document Entity Extractor (Python + SQL)

Reads raw invoice, receipt and credit-note text, extracts entities (document numbers, companies, dates, amounts, GST, reasons)
with Python, stores them in a SQLite database, and answers business questions with SQL.

```
data/sample_docs.txt  ->  src/extract.py  ->  src/load_db.py  ->  finance.db  ->  sql/queries.sql
   raw text              entity extraction      load tables          SQLite        analysis
```

## Run it
Needs Python 3.9+ only (no extra packages).
```
python src/run_queries.py      # extract -> build finance.db -> run all 11 queries
python src/export_report.py    # write the outstanding-balance report to report.csv
python src/extract.py          # see the extracted records only
pip install pytest && pytest   # run the tests
```
Run commands from the project's top folder.

## What each part teaches
| File | Concepts |
|---|---|
| `src/extract.py` | regular expressions, string parsing, functions, dicts, list comprehensions |
| `src/load_db.py` | `sqlite3`, parameterized inserts (no SQL injection), sets, foreign keys |
| `sql/schema.sql` | tables, PRIMARY KEY, FOREIGN KEY, UNIQUE, CHECK constraints |
| `sql/queries.sql` | JOIN, double JOIN, LEFT JOIN, GROUP BY, HAVING, subqueries (incl. correlated), CTE, window functions `RANK()` with `PARTITION BY` |
| `src/export_report.py` | reusing functions across modules, `csv` module |
| `test_extract.py` | unit testing with pytest |

## Study plan
1. Read `extract.py` and run it. Change a regex and see what breaks.
2. Open `finance.db` in [DB Browser for SQLite](https://sqlitebrowser.org/) and run each query by hand.
3. For every query, write in your own words what it answers and why LEFT JOIN / HAVING / RANK is needed.

## Already added
- GST on invoices and a GST-per-seller query (Q9)
- Credit notes (`CRN-...`) in extraction, schema and balance queries (Q3, Q7, Q10)
- Top buyer per month with `PARTITION BY` (Q11)
- CSV export of the balance report

## Practice ideas
1. Read documents from PDF files with `pdfplumber` instead of a text file.
2. Add a `debit note` document type that increases what a buyer owes.
3. Write a query for invoices more than 30 days overdue as of today (`date('now')`).
4. Add a test that checks every query in `queries.sql` runs without errors.
