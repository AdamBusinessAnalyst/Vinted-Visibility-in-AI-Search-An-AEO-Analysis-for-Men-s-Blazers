import csv
import sqlite3
from pathlib import Path

ANALYSIS_DIR = Path("analysis")
RESULTS_DIR = Path("results")


def main() -> None:
    con = sqlite3.connect(":memory:")
    con.executescript(Path("schema.sql").read_text())
    con.executescript(Path("data/seed.sql").read_text())
    RESULTS_DIR.mkdir(exist_ok=True)

    for sql_file in sorted(ANALYSIS_DIR.glob("*.sql")):
        cur = con.execute(sql_file.read_text())
        headers = [d[0] for d in cur.description]
        rows = cur.fetchall()
        with (RESULTS_DIR / f"{sql_file.stem}.csv").open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)
        print(f"\n=== {sql_file.name} ({len(rows)} rows) ===")
        print(" | ".join(headers))
        for row in rows[:10]:
            print(" | ".join(str(v) for v in row))


if __name__ == "__main__":
    main()
