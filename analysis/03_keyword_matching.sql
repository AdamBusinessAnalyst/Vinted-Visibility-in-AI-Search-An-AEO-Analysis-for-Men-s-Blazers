/*
OBJECTIVE: Keyword Effectiveness.
Here I am performing a "Fuzzy Join" to see if the text in a Vinted listing title
actually triggers a match in the AI's output description.
*/

SELECT
    v.brand,
    v.title as listing_title,
    ar.item_description_shown as ai_generated_desc,
    ar.rank_in_response
FROM Vinted_Listings v
JOIN AI_Responses ar
    -- The AI description is usually a substring or variation of the title.
    -- Using wildcards (%) to find partial string matches.
    -- Restricting to Vinted mentions so eBay/Depop items with similar wording don't match.
    ON ar.platform_mentioned = 'Vinted'
   AND v.title LIKE '%' || ar.item_description_shown || '%'
ORDER BY ar.rank_in_response ASC;