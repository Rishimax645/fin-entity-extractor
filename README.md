# Financial Document Entity Extractor (Python + SQL)

Reads raw invoice and receipt text, extracts entities (document numbers, companies, dates, amounts)
with Python, stores them in a SQLite database, and answers business questions with SQL.

```
data/sample_docs.txt  ->  src/extract.py  ->  src/load_db.py  ->  finance.db  ->  sql/queries.sql
   raw text              entity extraction      load tables          SQLite        analysis
```

## Run it
Needs Python 3.9+ only (no extra packages).
```
python src/run_queries.py      # extract -> build finance.db -> run all 8 queries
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
| `sql/queries.sql` | JOIN, self-style double JOIN, LEFT JOIN, GROUP BY, HAVING, subquery, CTE, window function `RANK()` |
| `test_extract.py` | unit testing with pytest |

## Study plan
1. Read `extract.py` and run it. Change a regex and see what breaks.
2. Open `finance.db` in [DB Browser for SQLite](https://sqlitebrowser.org/) and run each query by hand.
3. For every query, write in your own words what it answers and why LEFT JOIN / HAVING / RANK is needed.

## Extend it yourself (do these before you show this project anywhere)
1. Add 5 new documents to `sample_docs.txt`, including a **credit note** (`CRN-3001`), and handle it in Python and SQL.
2. Write a query: top buyer by total purchases in each month.
3. Add a `GST` amount to invoices and a query for total tax per seller.
4. Export Q3's result to `report.csv` using Python's `csv` module.
5. Read documents from a PDF with `pdfplumber` instead of a text file.
