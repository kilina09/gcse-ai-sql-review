-- Reviewed version. Each fix refers to a finding in REVIEW.md.

WITH student_answers AS (
    SELECT a.*
    FROM answers a
    WHERE a.answered_at BETWEEN '2026-09-01' AND '2026-12-19'
      AND a.source = 'student'                       -- F4: exclude model answers
),
latest AS (                                          -- F3: one answer per student per question
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY student_code, paper, question_no
                              ORDER BY answered_at DESC, answer_id DESC) AS rn
    FROM student_answers
)
SELECT
    q.paper,
    q.question_no,
    q.focus,
    COUNT(*)                                                    AS students,
    ROUND(100.0 * SUM(CASE WHEN l.mark >= q.level4_min          -- F2: boundary per question
                           THEN 1 ELSE 0 END) / COUNT(*), 1)    AS pct_level4
FROM latest l
JOIN questions q
  ON q.paper = l.paper AND q.question_no = l.question_no        -- F1: join on paper too
WHERE l.rn = 1
GROUP BY q.paper, q.question_no, q.focus
ORDER BY pct_level4;
