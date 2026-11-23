/*
OBJECTIVE: Share of Voice in the budget segment.
Of all AI recommendations priced under €20, what share goes to each platform?
*/

WITH budget AS (
    SELECT platform_mentioned
    FROM AI_Responses
    WHERE price_mentioned < 20
)
SELECT
    platform_mentioned,
    COUNT(*) AS mention_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM budget), 2) AS share_pct
FROM budget
GROUP BY platform_mentioned
ORDER BY share_pct DESC;
