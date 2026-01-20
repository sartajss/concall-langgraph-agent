# Concall LangGraph Agent (Gemma + Ollama)

This project analyzes company conference call transcripts (PDF) and produces:

- Company details
- High-level summary
- Management tone (Bullish / Neutral / Bearish)
- Triggers:
  - Next 0–3 months
  - Next 3–6 months
  - Beyond 6 months

## Setup

```bash
pip install -r requirements.txt
ollama pull gemma:2b
