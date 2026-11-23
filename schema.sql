DROP TABLE IF EXISTS AI_Responses;
DROP TABLE IF EXISTS Search_Queries;
DROP TABLE IF EXISTS Vinted_Listings;

CREATE TABLE Search_Queries (
    query_id     INTEGER PRIMARY KEY,
    query_text   TEXT NOT NULL,
    price_intent TEXT NOT NULL CHECK (price_intent IN ('budget', 'any', 'premium'))
);

CREATE TABLE Vinted_Listings (
    listing_id  INTEGER PRIMARY KEY,
    brand       TEXT NOT NULL,
    title       TEXT NOT NULL,
    price       NUMERIC(8, 2) NOT NULL,
    title_style TEXT NOT NULL CHECK (title_style IN ('structured', 'creative'))
);

CREATE TABLE AI_Responses (
    response_id            INTEGER PRIMARY KEY,
    query_id               INTEGER NOT NULL REFERENCES Search_Queries (query_id),
    rank_in_response       INTEGER NOT NULL,
    platform_mentioned     TEXT NOT NULL,
    price_mentioned        NUMERIC(8, 2) NOT NULL,
    item_description_shown TEXT NOT NULL
);
