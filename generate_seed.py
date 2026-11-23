import random
from pathlib import Path
from typing import List, Tuple

from pydantic import BaseModel

SEED = 42
QUERIES = 60
RESULTS_PER_QUERY = 5
LISTINGS = 40

PLATFORM_WEIGHTS = {"Vinted": 30, "eBay": 25, "Depop": 15, "Zalando": 15, "ASOS": 15}
PLATFORM_PRICE_RANGE = {
    "Vinted": (6, 45),
    "Depop": (12, 60),
    "eBay": (15, 90),
    "ASOS": (30, 120),
    "Zalando": (40, 160),
}
INTENT_PRICE_CAP = {"budget": 30.0, "any": 1000.0, "premium": 1000.0}
STRUCTURED_PICK_WEIGHT = 3
CREATIVE_PICK_WEIGHT = 1

BRANDS = ["Zara", "H&M", "Hugo Boss", "Massimo Dutti", "Mango", "Reserved", "Uniqlo", "COS"]
MATERIALS = ["Wool", "Linen", "Cotton", "Tweed", "Velvet"]
COLOURS = ["Navy", "Grey", "Black", "Beige", "Brown"]
SIZES = ["S", "M", "L", "XL"]
CREATIVE_TITLES = [
    "Cool jacket for parties",
    "Smart look, worn twice",
    "Perfect for weddings!!",
    "Office vibes jacket",
    "Vintage feel, great condition",
    "Nice one, must go",
]
QUERY_TEMPLATES = {
    "budget": ["cheap men's blazer under 30 euro", "budget wool blazer men", "second hand men's blazer"],
    "any": ["men's blazer", "navy blazer for men size M", "best men's blazer for office"],
    "premium": ["premium men's wool blazer", "Hugo Boss blazer men", "designer blazer for men"],
}


class Listing(BaseModel):
    listing_id: int
    brand: str
    title: str
    price: float
    title_style: str
    snippet: str


class Query(BaseModel):
    query_id: int
    query_text: str
    price_intent: str


class Response(BaseModel):
    response_id: int
    query_id: int
    rank_in_response: int
    platform_mentioned: str
    price_mentioned: float
    item_description_shown: str


def make_listings(rng: random.Random) -> List[Listing]:
    out: List[Listing] = []
    for i in range(1, LISTINGS + 1):
        brand = rng.choice(BRANDS)
        price = round(rng.uniform(*PLATFORM_PRICE_RANGE["Vinted"]), 2)
        if i % 2:
            core = f"{brand} {rng.choice(MATERIALS)} Blazer {rng.choice(COLOURS)}"
            title = f"{core} {rng.choice(SIZES)}"
            out.append(Listing(listing_id=i, brand=brand, title=title, price=price,
                               title_style="structured", snippet=core))
        else:
            title = f"{rng.choice(CREATIVE_TITLES)} #{i:02d}"
            out.append(Listing(listing_id=i, brand=brand, title=title, price=price,
                               title_style="creative", snippet=title))
    return out


def make_queries(rng: random.Random) -> List[Query]:
    intents = ["budget", "any", "premium"]
    return [
        Query(query_id=i, price_intent=(intent := intents[i % 3]),
              query_text=rng.choice(QUERY_TEMPLATES[intent]))
        for i in range(1, QUERIES + 1)
    ]


def make_responses(rng: random.Random, queries: List[Query], listings: List[Listing]) -> List[Response]:
    platforms = list(PLATFORM_WEIGHTS)
    weights = list(PLATFORM_WEIGHTS.values())
    pick_weights = [
        STRUCTURED_PICK_WEIGHT if listing.title_style == "structured" else CREATIVE_PICK_WEIGHT
        for listing in listings
    ]
    out: List[Response] = []
    rid = 1
    for q in queries:
        cap = INTENT_PRICE_CAP[q.price_intent]
        rank = 1
        while rank <= RESULTS_PER_QUERY:
            platform = rng.choices(platforms, weights)[0]
            if platform == "Vinted":
                listing = rng.choices(listings, pick_weights)[0]
                price, desc = listing.price, listing.snippet
            else:
                price = round(rng.uniform(*PLATFORM_PRICE_RANGE[platform]), 2)
                desc = f"{rng.choice(BRANDS)} {rng.choice(MATERIALS)} Blazer"
            if price > cap:
                continue
            out.append(Response(response_id=rid, query_id=q.query_id, rank_in_response=rank,
                                platform_mentioned=platform, price_mentioned=price,
                                item_description_shown=desc))
            rid += 1
            rank += 1
    return out


def sql_str(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def to_sql(queries: List[Query], listings: List[Listing], responses: List[Response]) -> str:
    rows: List[Tuple[str, List[str]]] = [
        ("Search_Queries (query_id, query_text, price_intent)",
         [f"({q.query_id}, {sql_str(q.query_text)}, {sql_str(q.price_intent)})" for q in queries]),
        ("Vinted_Listings (listing_id, brand, title, price, title_style)",
         [f"({v.listing_id}, {sql_str(v.brand)}, {sql_str(v.title)}, {v.price}, {sql_str(v.title_style)})"
          for v in listings]),
        ("AI_Responses (response_id, query_id, rank_in_response, platform_mentioned, "
         "price_mentioned, item_description_shown)",
         [f"({r.response_id}, {r.query_id}, {r.rank_in_response}, {sql_str(r.platform_mentioned)}, "
          f"{r.price_mentioned}, {sql_str(r.item_description_shown)})" for r in responses]),
    ]
    return "\n\n".join(f"INSERT INTO {table} VALUES\n" + ",\n".join(values) + ";" for table, values in rows) + "\n"


def main() -> None:
    rng = random.Random(SEED)
    listings = make_listings(rng)
    queries = make_queries(rng)
    responses = make_responses(rng, queries, listings)
    Path("data/seed.sql").write_text(to_sql(queries, listings, responses))
    print(f"Wrote data/seed.sql: {len(queries)} queries, {len(listings)} listings, {len(responses)} responses")


if __name__ == "__main__":
    main()
