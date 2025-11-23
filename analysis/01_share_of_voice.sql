/*
OBJECTIVE: Calculate "Share of Voice."
I need to see the percentage breakdown of how often each platform 
is recommended relative to the total volume of AI responses.
*/

SELECT
    platform_mentioned,
    COUNT(*) as mention_count,
    -- Calculating the percentage share. 
    -- I multiplied by 100.0 to cast as float and avoid integer division truncation.
    ROUND(
        (COUNT(*) * 100.0 / (SELECT COUNT(*) FROM AI_Responses)), 
    2) as visibility_percentage
FROM AI_Responses
GROUP BY platform_mentioned
ORDER BY visibility_percentage DESC;