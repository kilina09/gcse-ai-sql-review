# Review: AI-generated SQL for "weakest reading question this term"

**Reviewer:** Marharyta Kaliuzhna
**Context:** 1:1 tutoring records, AQA GCSE English Language (8700), Paper 1 and Paper 2, Q2–Q4
**Query under review:** `sql/01_ai_generated.sql`
**Definitions used:** `metrics.yml`

## Summary

The query runs without errors. It names Q2 as the weakest question and shows Q4 at 99% Level 4.
After review, Paper 1 Q3 (structure) is the weakest at 7%. Q4 sits at 43%.

The AI output would send teaching time to the wrong skill.

| Question | AI-generated | Reviewed |
|---|---:|---:|
| P1 Q2 Language | 35.3% | 28.6% |
| P1 Q3 Structure | 47.9% | **7.1%** |
| P1 Q4 Evaluation | 99.1% | 42.9% |
| P2 Q2 Summary | 35.3% | 57.1% |
| P2 Q3 Language | 47.9% | 14.3% |
| P2 Q4 Comparison | 99.1% | 42.9% |

A first warning sign sits in the AI output itself: each Paper 1 row is identical to its Paper 2 pair.

## Findings

| # | Finding | Type | Effect |
|---|---|---|---|
| F1 | `questions` is joined on `question_no` only. P1 Q3 and P2 Q3 answers fall into both groups; 320 answers become 640 rows. | Join on incomplete key | Paper pairs stop being identical; P1 Q3 drops to 10.6% |
| F2 | Level 4 is `mark >= 7` for every question. That fits /8 questions only. On Q4 (/20, /16) almost any answer passes; on P2 Q3 (/12) the bar is too low. | Mark-scheme logic | Q4 falls from ~99% to 36–39%; P2 Q3 from 84% to 18% |
| F3 | Every attempt counts. One student answered one question 10 times; frequent practisers weigh more. | Unit of analysis | Measure becomes "students now at Level 4" |
| F4 | The tutor's model answers (`source = 'model_answer'`) sit in the same table at full marks. | Data hygiene | Every question loses an inflated "student"; P1 Q3 reaches 7.1% |

F1 and F2 need knowledge of the exam, not of SQL. A reviewer must know that question numbers repeat across papers and that maxima differ.
F3 is a pedagogical decision. The prompt said "my students", so the unit is the student, not the attempt.

## How each was found

- **F1:** identical paper pairs in the output; row count after the join is double the answers count.
- **F2:** checked the threshold against `questions.max_mark` and the AQA mark scheme.
- **F3:** counted attempts per student per question.
- **F4:** profiled `answers.source`; found a student code `S00` with marks at the maximum.

All diagnostics run with `python compare.py`.

## Open questions

- Latest attempt or best attempt? Latest shows the current state; best shows what a student can reach.
- Progress needs a separate metric: first versus latest attempt per student.
- Q1 has no levels and Q5 splits content (/24) and technical accuracy (/16). Both need their own definitions before inclusion.

---

# Test 2: prompt with schema

**Query under review:** `sql/03_ai_with_schema.sql`

The second prompt gave the assistant the table and column names, the term dates and the same question.
The assistant saw `paper`, `level4_min` and `source`, but no values and no explanation.

## Result

| Question | Test 1 (no schema) | Test 2 (schema) | Reviewed |
|---|---:|---:|---:|
| P1 Q3 Structure | 47.9% | 4.5% | 7.1% |
| P2 Q3 Language | 47.9% | 13.0% | 14.3% |
| P1 Q2 Language | 35.3% | 25.0% | 28.6% |
| P2 Q4 Comparison | 99.1% | 31.8% | 42.9% |
| P1 Q4 Evaluation | 99.1% | 36.2% | 42.9% |
| P2 Q2 Summary | 35.3% | 38.9% | 57.1% |

The weakest question is now correct. The figures and the middle of the ranking are not.

## Findings

| # | Test 2 | Comment |
|---|---|---|
| F1 | Fixed | The schema showed two key columns. The join uses both. |
| F2 | Fixed | The column name `level4_min` carried the rule. |
| F3 | Not fixed | Counts attempts (44–58 per question), not 14 students. The assistant's own advice, `HAVING COUNT(*) >= 5`, treats the answer as the unit. Frequent practisers pull shares down with early weak attempts: P2 Q2 shows 38.9% against 57.1%. |
| F4 | Fixed by accident | No filter on `source`. The assistant guessed values such as mock or homework and did not anticipate model answers. The join to `students` drops `S00` because the tutor's code is not in that table. Adding `S00` to `students` would bring the model answers back with no change to the query. |

## Observations

- A schema fixes errors that column names can explain. It does not fix errors that live in a teaching decision, such as the unit of analysis.
- A correct headline is weak evidence of a correct query. F3 changes every row except the one the question asked about.
- F4 shows a separate risk: a query right for the wrong reason breaks when the data changes, not when the code does.
