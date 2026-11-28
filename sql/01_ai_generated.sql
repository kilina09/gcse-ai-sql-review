-- Prompt given to the AI assistant:
-- "Which reading question is weakest for my students this autumn term?
--  Show the share of Level 4 answers per question, lowest first."
-- Query returned by the assistant (unchanged):

SELECT
    q.paper,
    q.question_no,
    q.focus,
    COUNT(*)                                                    AS answers,
    ROUND(100.0 * SUM(CASE WHEN a.mark >= 7 THEN 1 ELSE 0 END)
          / COUNT(*), 1)                                        AS pct_level4
FROM answers a
JOIN questions q ON q.question_no = a.question_no
WHERE a.answered_at BETWEEN '2026-09-01' AND '2026-12-19'
GROUP BY q.paper, q.question_no, q.focus
ORDER BY pct_level4;
