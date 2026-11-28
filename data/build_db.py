"""Build a synthetic SQLite database of 1:1 GCSE English Language tutoring records.

AQA English Language 8700, Paper 1 and Paper 2, questions 2-4.
Students are coded (S01, S02...), no personal data.

The data holds four traps an AI-generated query can miss:
- question numbers repeat across papers (P1 Q3 is not P2 Q3);
- mark maxima and Level 4 boundaries differ by question;
- students answer the same question several times during the term;
- the tutor's own model answers are stored in the same table.
"""
import random
import sqlite3
from datetime import date, timedelta
from pathlib import Path

random.seed(7)
DB = Path(__file__).parent / "gcse.db"
DB.unlink(missing_ok=True)
con = sqlite3.connect(DB)
cur = con.cursor()

cur.executescript("""
CREATE TABLE questions (
    paper        INTEGER,   -- 1 or 2
    question_no  INTEGER,
    focus        TEXT,
    max_mark     INTEGER,
    level4_min   INTEGER,   -- lowest mark in Level 4 (AQA mark scheme)
    PRIMARY KEY (paper, question_no)
);
CREATE TABLE students (
    student_code TEXT PRIMARY KEY,
    year_group   INTEGER
);
CREATE TABLE answers (
    answer_id    INTEGER PRIMARY KEY,
    student_code TEXT,
    paper        INTEGER,
    question_no  INTEGER,
    answered_at  TEXT,
    mark         INTEGER,
    source       TEXT       -- student | model_answer
);
""")

# paper, q, focus, max, level4_min, typical share of max achieved (difficulty)
QUESTIONS = [
    (1, 2, "Language analysis",            8,  7, 0.66),
    (1, 3, "Structure analysis",           8,  7, 0.52),
    (1, 4, "Evaluation",                  20, 16, 0.62),
    (2, 2, "Summary of differences",       8,  7, 0.68),
    (2, 3, "Language analysis",           12, 10, 0.60),
    (2, 4, "Comparison of viewpoints",    16, 13, 0.63),
]
cur.executemany("INSERT INTO questions VALUES (?,?,?,?,?)", [q[:5] for q in QUESTIONS])

students = [(f"S{i:02d}", random.choice([10, 11, 11])) for i in range(1, 15)]
cur.executemany("INSERT INTO students VALUES (?,?)", students)

term_start = date(2026, 9, 7)
aid = 1
for code, _ in students:
    ability = random.gauss(0, 0.10)
    # some students practise far more than others
    intensity = random.choice([1, 1, 2, 3, 5])
    for paper, q, _, mx, l4, diff in QUESTIONS:
        n = random.randint(1, 2) * intensity
        for k in range(n):
            growth = 0.04 * k                        # improvement with practice
            share = min(1.0, max(0.0, random.gauss(diff + ability + growth, 0.10)))
            day = term_start + timedelta(days=int(k * 70 / max(n, 1)) + random.randint(0, 6))
            cur.execute("INSERT INTO answers VALUES (?,?,?,?,?,?,?)",
                        (aid, code, paper, q, day.isoformat(), round(share * mx), "student"))
            aid += 1

# tutor's model answers, all full or near-full marks, stored for students to study
for paper, q, _, mx, l4, _ in QUESTIONS:
    for _ in range(3):
        cur.execute("INSERT INTO answers VALUES (?,?,?,?,?,?,?)",
                    (aid, "S00", paper, q, "2026-09-05", mx - random.randint(0, 1), "model_answer"))
        aid += 1

con.commit()
con.close()
print(f"Built {DB}")
