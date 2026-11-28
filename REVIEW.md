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
