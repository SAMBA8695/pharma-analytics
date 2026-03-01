# analytics/schema.py

ISSUE_SCHEMA = """
Return ONLY valid JSON array.

Each object must follow exactly this schema:

{
  "product": "string",
  "issue_type": "Quality | Pricing | Competition | Safety | Logistics | Training | Scheme | Technology | Other",
  "description": "string",
  "severity": "High | Medium | Low",
  "source": "Doctor | Chemist | MR | Manager | Stockist | Unknown",
  "batch": "string or null",
  "region": "string or null",
  "date": "YYYY-MM-DD or null"
}

Rules:
- Extract only real issues.
- Do NOT hallucinate.
- Ignore greetings, jokes, casual chat.
- If information is missing, use null.
- Output must be pure JSON.
"""
