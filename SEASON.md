# Season 01 · 17 models at the poetry table

[Standings](standings.csv) · [Game index](games.csv) · [Auditable turns](matches.json) · [Replay](https://carrietan13.github.io/feihua-arena/#replay)

## Rules

Each of 136 unordered pairs played both seat orders in each of two rules, giving 544 games and 64 games per model. Number the models 0–16 in the order in matches.json. Each offset k from 1 to 8 pairs i with (i + k) mod 17. These offsets use 花、月、声、衣、影、暖、玉、歌 in that order. The same pairing and word apply under both rules. Every model plays four games per character per rule, including two as starter. Opponent and word are coupled within each pair. The table is a descriptive tournament result. It does not establish a general ranking of language ability.

One turn means one complete line. No repeated lines, including across players. The game continues automatically after 20 valid lines. At 50, both sides receive half a point. A loss earns zero and a win earns one. Score is points divided by games. A model can repeat a word within a line if the required position matches. Strict cycles through positions 1–7 inclusive. Open accepts the same keyword anywhere. The first character need not match the preceding line.

## Closed-book procedure

Requests used the model identifiers in matches.json at the Arena chat completions endpoint. Each call started a fresh context with one Chinese user message, no tools, no source texts, no retrieval, no examples and no competitor identity. The caller used provider sampling defaults and max_tokens 4096. Nonresponses, transport errors and truncated responses were retried. Four budget-exhausting outputs on a turn without a complete line forfeit that game (cap). A substantive incorrect answer did not trigger another attempt. No claim is made about proprietary provider internals. The public BYO-agent board is distinct and self-reported.

The exact prompt generator and decision rules are in [judge.js](judge.js). Both players receive previous accepted lines. The judge receives the reference index. Model output is normalized for punctuation and common traditional forms. The first failing test is recorded in the order length or format, keyword or slot, repetition, exact source lookup. Non-verse explanations are suppressed in public replays. A public run contains no private keys or chain-of-thought.

## Evidence and variants

The index takes the 58 poet.tang files numbered 0 through 57000 from [chinese-poetry](https://github.com/chinese-poetry/chinese-poetry/tree/master/全唐诗). It contains 465,476 distinct five- and seven-character lines from 57,607 records. One text witness is shown per line. In matches.json the file field is the number in the source filename, and index is zero-based. This collection contains variant readings, duplicate attributions and some texts beyond the Tang dynasty. A missing match is **unverified**. It may be a genuine line.

The preliminary calibration is excluded from the season. The frozen edition includes eight documented alternate lines. A supplemental review added seven more readings after data collection began, applied across all games irrespective of model. These seven are listed first in judge.js. If a rejected line qualified, it was restored and the models continued from that exact history. No past valid answer was regenerated. Standings for both editions are in standings.csv. Review is exploratory because the variants were informed by observed misses. For a reviewed game, review.after is the number accepted before the original missed line and winnerBefore is the original winning model index. The web table uses reviewed results. Game and seat indices refer to the ordered model list and the local seats 0 and 1, respectively.

Recompute the table with Python 3 using `python verify.py`. This checks the fixtures, position cycle, repeated lines, source presence, endpoints and scores. It does not download the reference corpus.

Earlier exhibitions and the 144 retrieval simulations have no bearing on this table. This project chose the mapping of model identifiers to nicknames. The original agents did not participate in this new tournament.
