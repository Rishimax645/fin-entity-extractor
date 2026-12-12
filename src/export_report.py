"""Step 4: export the outstanding-balance report (Q3) to a CSV file."""
import csv
from load_db import build
from run_queries import load_queries

OUT = "report.csv"


def export(con, out=OUT):
    sql = next(q for q in load_queries() if q.startswith("-- Q3."))
    cur = con.execute(sql)
    with open(out, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([c[0] for c in cur.description])
        writer.writerows(cur.fetchall())
    return out


if __name__ == "__main__":
    print(f"Report written to {export(build())}")
