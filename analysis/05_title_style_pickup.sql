/*
OBJECTIVE: Does title structure affect AI pickup?
Each Vinted AI mention is matched to listing titles with a fuzzy (LIKE) join,
then counted once per title style so similar titles don't double count.
*/

WITH matches AS (
    SELECT DISTINCT ar.response_id, v.title_style, v.listing_id
    FROM AI_Responses ar
    JOIN Vinted_Listings v
        ON v.title LIKE '%' || ar.item_description_shown || '%'
    WHERE ar.platform_mentioned = 'Vinted'
),
per_style AS (
    SELECT title_style, COUNT(*) AS listings
    FROM Vinted_Listings
    GROUP BY title_style
),
mentions AS (
    SELECT
        title_style,
        COUNT(DISTINCT response_id) AS ai_mentions,
        COUNT(DISTINCT listing_id) AS listings_mentioned
    FROM matches
    GROUP BY title_style
)
SELECT
    p.title_style,
    p.listings,
    COALESCE(m.ai_mentions, 0) AS ai_mentions,
    ROUND(COALESCE(m.ai_mentions, 0) * 1.0 / p.listings, 2) AS mentions_per_listing,
    COALESCE(m.listings_mentioned, 0) AS listings_mentioned_at_least_once
FROM per_style p
LEFT JOIN mentions m ON m.title_style = p.title_style
ORDER BY mentions_per_listing DESC;
