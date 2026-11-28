"""Run the AI-generated and the reviewed query side by side, plus diagnostics."""
import sqlite3
from pathlib import Path

root = Path(__file__).parent
con = sqlite3.connect(root / "data" / "gcse.db")


def show(title, sql):
    cur = con.execute(sql)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    print(f"\n{title}")
    print("  ".join(f"{c:>24}" if c == "focus" else f"{c:>11}" for c in cols))
    for r in rows:
        print("  ".join(f"{v:>24}" if cols[i] == "focus" else f"{v!s:>11}" for i, v in enumerate(r)))


for name in ["01_ai_generated.sql", "03_ai_with_schema.sql", "02_reviewed.sql"]:
    show(name, (root / "sql" / name).read_text())

q = lambda s: con.execute(s).fetchone()[0]
print("\nDiagnostics")
print("answers in term:                       ", q("SELECT COUNT(*) FROM answers WHERE answered_at BETWEEN '2026-09-01' AND '2026-12-19'"))
print("rows after join on question_no only:   ", q("SELECT COUNT(*) FROM answers a JOIN questions q ON q.question_no=a.question_no WHERE a.answered_at BETWEEN '2026-09-01' AND '2026-12-19'"))
print("model answers in table:                ", q("SELECT COUNT(*) FROM answers WHERE source='model_answer'"))
print("max attempts by one student on one question:",
      q("SELECT MAX(c) FROM (SELECT COUNT(*) c FROM answers WHERE source='student' GROUP BY student_code, paper, question_no)"))
