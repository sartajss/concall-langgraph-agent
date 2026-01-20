ANALYSIS_PROMPT_TEMPLATE = """
You are analyzing a single company's earnings / conference call transcript.

IMPORTANT RULES:
- Identify the ONE primary company whose earnings call this is.
- Ignore all other companies mentioned (competitors, partners, customers, suppliers, etc.).
- Ignore analyst firm names.
- Do NOT treat executive names as companies.

Your tasks:

1. Extract the primary company details:
   - Company name
   - Ticker (if mentioned)
   - Sector / industry (infer if needed)
   - Quarter or period (if mentioned)

2. Create a concise, high-quality summary of the call focused ONLY on the primary company.

3. Infer management tone (Bullish / Neutral / Bearish).

4. Extract forward-looking triggers:
   - Next 0–3 months
   - Next 3–6 months
   - Beyond 6 months

Return the answer in this structure:

# Company details
- Name: <primary company>
- Ticker: <ticker or "not mentioned">
- Sector: <sector or inferred>
- Period: <quarter/year or "not mentioned">

# High-level summary
- ...

# Management tone
- Overall tone: <Bullish / Neutral / Bearish>
- Rationale:
  - ...

# Triggers: next 0–3 months
- ...

# Triggers: next 3–6 months
- ...

# Triggers: beyond 6 months
- ...

Transcript chunk:
\"\"\"{chunk}\"\"\"
"""


MERGE_PROMPT_TEMPLATE = """
You are merging analyses of multiple chunks of the SAME company's earnings call.

HARD RULES:
- The final report must contain ONLY ONE company.
- Ignore any other companies mentioned in any chunk.
- If different chunks infer different companies, choose the company that appears MOST consistently.

Return the final answer in this structure:

# Company details
- Name: <primary company>
- Ticker: <ticker>
- Sector: <sector>
- Period: <best combined inference>

# High-level summary
...

# Management tone
- Overall tone: <Bullish / Neutral / Bearish>
- Rationale:
  - ...

# Triggers: next 0–3 months
...

# Triggers: next 3–6 months
...

# Triggers: beyond 6 months
...

Here are the chunk-level analyses:
\"\"\"{all_analyses}\"\"\"
"""
