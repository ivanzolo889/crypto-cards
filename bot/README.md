# Крипто-новости → Threads

Каждые 30 минут GitHub Actions запускает `bot.py`:

1. читает RSS официальных источников из `sources.json` (SEC, CFTC, ФРС, ЕЦБ, Bitcoin Core, Ethereum Foundation, Solana, Tether, Kraken, Binance — официальный Telegram-канал, OKX — официальный API объявлений);
2. берёт только новые записи за последние 48 часов;
3. Claude отбирает значимое для крипторынка и пишет пост на русском **строго по тексту первоисточника** (без прогнозов и советов, в конце «Источник: …»);
4. публикует не больше 1 поста за запуск и 10 в сутки, сначала самое важное.

Режимы (переменная репозитория `MODE`):
- `draft` (по умолчанию): ничего не публикуется, посты пишутся в `state/drafts.md` для проверки;
- `live`: посты уходят в Threads.

## Настройка (один раз)

1. **Репозиторий**: приватный репозиторий на GitHub с этими файлами.
2. **Ключ Claude API**: console.anthropic.com → API Keys → создать ключ.
3. **Токен Threads**:
   - developers.facebook.com → Create App → сценарий «Access the Threads API»;
   - в разрешениях включить `threads_basic` и `threads_content_publish`;
   - в App roles → Roles добавить свой аккаунт Threads как Threads Tester и принять приглашение в Threads (Настройки → Аккаунт → Веб-сайт разрешения);
   - в разделе Threads API → «User Token Generator» сгенерировать долгоживущий токен (60 дней).
4. **Секреты** (Settings → Secrets and variables → Actions → New repository secret):
   - `ANTHROPIC_API_KEY`
   - `THREADS_ACCESS_TOKEN`
   - `GH_PAT` (необязательно): fine-grained токен GitHub с правом *Secrets: Read and write* на этот репозиторий, чтобы токен Threads продлевался сам (workflow `refresh-threads-token`, 1-го и 15-го числа).
5. **Переменные** (вкладка Variables), необязательно: `MODE`, `MAX_POSTS_PER_RUN`, `MAX_POSTS_PER_DAY`, `INCLUDE_LINK` (1 = добавлять ссылку на первоисточник).

Первый запуск только запоминает текущие записи, чтобы не выложить старые новости.

## Добавить источник

Допишите в `sources.json` строку с названием (как оно будет в «Источник: …») и адресом RSS.
