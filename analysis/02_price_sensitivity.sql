/*
OBJECTIVE: Analyze Price Bias.
I want to categorize prices into buckets to see if the AI has a 
preference for "Budget" vs "Premium" items when suggesting Vinted.
*/

SELECT
    -- Using a CASE statement to segment the continuous price variable into readable categories
    CASE
        WHEN price_mentioned < 20 THEN 'Budget (< €20)'
        WHEN price_mentioned BETWEEN 20 AND 50 THEN 'Mid-Range (€20-€50)'
        ELSE 'Premium (> €50)'
    END as price_tier,
    COUNT(*) as frequency
FROM AI_Responses
WHERE platform_mentioned = 'Vinted' -- Isolating Vinted data to analyze internal trends
GROUP BY 1 -- Grouping by the first column (price_tier)
ORDER BY frequency DESC;