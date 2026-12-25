import csv
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else ROOT / "sample.csv"
    if len(sys.argv) > 2:
        raise SystemExit("Usage: python run.py [input.csv]")
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE purchases(customer_id TEXT, member INTEGER, amount INTEGER, channel TEXT)")
    with path.open(encoding="utf-8-sig", newline="") as source:
        for n, row in enumerate(csv.DictReader(source), 2):
            uid = row["Customer_ID"].strip()
            flag = row["Customer_Loyalty_Program_Member"].strip().upper()
            channel = row["Purchase_Channel"].strip()
            if not uid or not channel or flag not in ("TRUE", "FALSE"):
                raise ValueError(f"Missing ID, channel or invalid membership at row {n}")
            con.execute("INSERT INTO purchases VALUES (?, ?, ?, ?)",
                        (uid, int(flag == "TRUE"), int(row["Purchase_Amount"]), channel))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    for name in ("analysis.sql", "channels.sql"):
        result = con.execute((ROOT / name).read_text(encoding="utf-8"))
        writer.writerow([field[0] for field in result.description])
        writer.writerows(result)
        writer.writerow([])
    con.close()


if __name__ == "__main__":
    main()
