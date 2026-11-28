-- Test 2. Prompt included the table schema (see REVIEW.md, Test 2).
-- Query returned by the assistant (unchanged):

SELECT
    q.paper,
    q.question_no,
    q.focus,
    COUNT(*)                                   AS answers,
    SUM(a.mark >= q.level4_min)                AS level4_answers,
    ROUND(100.0 * SUM(a.mark >= q.level4_min)
                / COUNT(*), 1)                 AS level4_pct
FROM answers   a
JOIN questions q ON q.paper = a.paper
                AND q.question_no = a.question_no
JOIN students  s ON s.student_code = a.student_code
WHERE a.answered_at >= '2026-09-01'
  AND a.answered_at <  '2026-12-20'
  AND q.question_no BETWEEN 1 AND 4
  AND q.level4_min IS NOT NULL
  AND a.mark IS NOT NULL
GROUP BY q.paper, q.question_no, q.focus
ORDER BY level4_pct ASC, answers DESC;
