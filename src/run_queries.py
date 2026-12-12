"""Step 3: run every query in sql/queries.sql and print the results as tables."""
import sqlite3
from load_db import build


def run(con, path="sql/queries.sql"):
    with open(path, encoding="utf-8") as f:
        blocks = [b.strip() for b in f.read().split("\n\n") if b.strip()]
    for block in blocks:
        title = block.splitlines()[0].lstrip("- ")
        cur = con.execute(block)
        cols = [c[0] for c in cur.description]
        print(f"\n{title}")
        print(" | ".join(cols))
        for row in cur.fetchall():
            print(" | ".join(str(v) for v in row))


if __name__ == "__main__":
    run(build())
