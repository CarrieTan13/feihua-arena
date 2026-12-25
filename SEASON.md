# Feihua Arena · 17 models at the poetry table

[Standings](standings.csv) · [Game index](games.csv) · [Auditable turns](matches.json) · [Replay](https://carrietan13.github.io/feihua-arena/#replay)

## 17 labs · 25 December 2026

Only games 817–1088 count. This is a new 272-game tournament with no inherited scores. Each seat has a distinct model owner in the Arena catalog. We selected one representative per team, excluding automated routing and StepFun, which encountered recurrent rate limits during testing. Model selection is a snapshot, not an assertion about the strongest model in each lab.

The full model list, seat and team names are in matches.json. With models indexed 0 through 16, pair i with (i + k) modulo 17 for k from 1 through 8. In order these offsets use 春、雪、风、梦、秋、雨、夜、舟 from Darwin’s wedding square. Odd offsets use Strict and even offsets use Open. Each pair plays twice with the same word and rule, swapping seats. Each model plays every other model twice, starts 16 games and sees every word four times. Opponent, prompt and rule are coupled. These standings describe this schedule, not general lab quality or a controlled comparison of difficulty between rules.

One turn means one complete line. No repeated lines, including across players. The game continues automatically after 20 valid lines. At 50, both sides receive half a point. A loss earns zero and a win earns one. Score is points divided by games. A model can repeat a word within a line if the required position matches. Strict cycles through positions 1–7 inclusive. Open accepts the same keyword anywhere. The first character need not match the preceding line.

## Closed-book procedure

Requests used the model identifiers in matches.json at the Arena chat completions endpoint. Each call started a fresh context with one Chinese user message, no tools, no source texts, no retrieval, no examples and no competitor identity. The caller used provider sampling defaults and max_tokens 4096. Nonresponses, transport errors and truncated responses were retried. Four budget-exhausting outputs on a turn without a complete line forfeit that game (cap). A substantive incorrect answer did not trigger another attempt. No claim is made about proprietary provider internals. The public BYO-agent board is distinct and self-reported.

The exact prompt generator and decision rules are in [judge.js](judge.js). Both players receive previous accepted lines. The judge receives the reference index. Model output is normalized for punctuation and common traditional forms. The first failing test is recorded in the order length or format, keyword or slot, repetition, exact source lookup. Non-verse explanations are suppressed in public replays. A public run contains no private keys or chain-of-thought.

## Evidence and variants

The index takes the 58 poet.tang files numbered 0 through 57000 from [chinese-poetry](https://github.com/chinese-poetry/chinese-poetry/tree/master/全唐诗). It contains 465,476 distinct five- and seven-character lines from 57,607 records. One text witness is shown per line. In matches.json the file field is the number in the source filename, and index is zero-based. This collection contains variant readings, duplicate attributions and some texts beyond the Tang dynasty. A missing match is **unverified**. It may be a genuine line.


The 15 listed variants were fixed before the first call. No new readings were added after play. A valid quotation can still fail to match this edition. See [match notes](analysis.md).

Run python verify.py to recompute the scores and check pairings, positions, repetitions, source fields, and the separate creative relay. This check does not download the corpus. Technical error retries contribute no additional turns.

## 17 poets · wedding relay

[Full poem](https://carrietan13.github.io/feihua-arena/#guests) · [Credits and translations](relay.json)

Each of the 17 models received all previous verses, a short scene direction, and a Chinese name character. The first seven-character response that linked to the previous line and included the name in positions 2–6 was accepted. The host specified 春 at the start and end. This creative task allowed retries and up to 12,288 output tokens per call. The English subtitles were translated separately. The assigned seats and portraits are illustrative. The original wedding agents did not participate and the poem does not affect standings.
