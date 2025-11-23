# Vinted Visibility in AI Search: An AEO Analysis

## Project Background
As a user of Vinted based in Lithuania, I've noticed the shift from Googling products to asking LLMs like ChatGPT. I wanted to investigate **Answer Engine Optimization (AEO)**: When a user asks for a "Men's Blazer," does the AI recommend Vinted, or does it favor competitors like eBay or Depop?

Since AEO data tools don't exist yet, I built a SQL project to analyze simulated search behaviors and identify what makes a listing "AI-friendly."

## The Questions I Wanted to Answer
1. **Share of Voice:** How often does Vinted appear compared to global giants like eBay?
2. **Price Bias:** Does the AI favor listings under a certain price point?
3. **Keyword Strategy:** Do "messy" titles (e.g., "Cool jacket") fail compared to structured titles (Brand + Material + Size)?

## How I Structured the Data
I designed a normalized relational schema to track queries and responses:
* **`Search_Queries`**: The prompts fed into the AI.
* **`AI_Responses`**: The output (Rank, Price, Description).
* **`Vinted_Listings`**: A control group of inventory to test title matching.

## Key Findings
* **Vinted owns the low-end:** My analysis showed Vinted had a 75% share of voice for queries under €20.
* **Structured Data Wins:** Listings with clear "Brand + Item" structures in the title were 3x more likely to be picked up by the AI than listings with creative descriptions.

## Technical Skills Used
* **SQL:** Complex joins, conditional logic (`CASE`), and aggregations.
* **Data Modeling:** Schema design and data normalization.
* **AEO/SEO Analysis:** Interpreting search intent.
