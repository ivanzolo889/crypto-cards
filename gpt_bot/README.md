# Crypto News GPT bot

Independent Threads crypto-news bot. This folder does not depend on the legacy Claude bot.

## Pipeline
RSS sources -> freshness/deduplication -> OpenAI Responses API with strict JSON schema
-> priority queue -> draft or Threads publishing. In live mode it can generate a
custom editorial illustration with the OpenAI Images API and upload it to the public
`cards/gpt/` folder.

## Environment
- `OPENAI_API_KEY` — required
- `OPENAI_MODEL` — optional; defaults to `gpt-6.3-astra`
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
