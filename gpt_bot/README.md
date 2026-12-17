# Crypto News GPT bot

Independent Threads crypto-news bot. This folder does not depend on the legacy bot. The editorial voice is a knowledgeable crypto-community creator: conversational, factual, and analytical. Posts explain potential BTC/ETH/altcoin and broader market impact without price promises or trading signals. Every post includes a financial-disclaimer line.

## Pipeline
RSS sources -> freshness/deduplication -> OpenAI Responses API with strict JSON schema
-> priority queue -> draft or Threads publishing. In live mode it can generate a
original AI-generated editorial illustration with the OpenAI Images API; no third-party news photos are used and upload it to the public
`cards/gpt/` folder.

## Environment
- `OPENAI_API_KEY` — required
- `OPENAI_MODEL` — optional; defaults to `gpt-6.3-astra` (Responses API model)
- `MODE` — `draft` by default; set to `live` only after manual verification
- `THREADS_ACCESS_TOKEN` — required for live publishing
- `GITHUB_TOKEN` — required to upload generated illustrations
- `CARDS_REPO` — optional, defaults to `ivanzolo889/crypto-cards`
- `MAX_POSTS_PER_RUN` — default 1
- `MAX_POSTS_PER_DAY` — default 10

## Local test
```bash
pip install -r requirements.txt
OPENAI_API_KEY=... MODE=draft python main.py
```

Never commit API keys, access tokens, or generated state files.
