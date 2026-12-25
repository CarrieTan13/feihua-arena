# 原赛规程 · Original tournament

[中文](#中文) · [English](#english) · [当前主榜 · Current standings](robustness.md)

## 中文

[原赛榜](standings.csv) · [对局目录](games.csv) · [逐句记录](matches.json) · [回放](https://carrietan13.github.io/feihua-arena/#replay)

### 17 个团队 · 2026 年 12 月 25 日

本档案只计第 817–1088 局，共 272 局，成绩从零开始。按 Arena 目录中的模型所有者，每家选一席。排除自动路由和测试中频繁限流的 StepFun。选型仅反映当时情况，不能据此认定各家最强模型。

模型、席位和团队见 matches.json。编号 0 到 16，模型 i 与 (i + k) 对 17 取余所得的模型配对。k 从 1 到 8 依次对应婚礼方阵中的春、雪、风、梦、秋、雨、夜、舟。奇数用严格版，偶数用大会版。每对在同字同规则下交换先后手。每席共 32 局，先手 16 局，每字 4 局。对手、令字和赛制相互关联，无法单独比较赛制难度或推断团队总体水平。

每次答完整一句，全场不得重句。合计 20 句后自动加赛，50 句平局。胜、平、负分别得 1、0.5、0 分，得分率为总分除以场数。严格版按第 1 至 7 字循环，允许一句多次出现令字。大会版不限位置。无需首尾接龙。

### 闭卷与判分

通过 Arena 聊天补全接口使用 matches.json 中的模型标识。每次新建上下文，仅给一条中文用户消息，不提供工具、底本、检索、示例或对手身份。采用各提供方默认采样参数，max_tokens 为 4096。无响应、传输故障和截断可重试。同一轮四次耗尽额度仍未答完判负（cap）。实质性错答不重试。无法推断供应商内部行为。公开自带智能体榜为独立自报榜。

[judge.js](judge.js) 给出提示生成及判分逻辑。双方都看到此前通过的诗句，裁判持有索引。规范标点与常见繁体字后依次检查格式和字数、令字及位置、重复、底本精确匹配。仅记录首个失败原因。公开回放隐去非诗句解释，不含密钥或内部推理。

### 底本与异文

索引取自 [chinese-poetry](https://github.com/chinese-poetry/chinese-poetry/tree/master/全唐诗) 的 58 个 poet.tang 文件，编号 0 至 57000，共 57,607 条记录，去重得到 465,476 句五言和七言诗。每句展示一条出处。matches.json 中 file 为文件编号，index 为从零开始的篇目序号。底本包含异文、重复归属及少量唐代以外的作品。未核验的句子仍可能有真实出处。

15 条认可异文在首轮调用前固定，赛后未增补。详见[赛况与判罚](analysis.md)。运行 `python verify.py` 可复算得分并检查配对、位置、重复、出处字段和独立联诗，不下载底本。技术重试不增加轮次。

### 婚礼联诗

[全诗](https://carrietan13.github.io/feihua-arena/#guests) · [署名与翻译](relay.json)

17 个模型各自收到此前全部诗句、简短情境和一个中文名字用字。首个能接上句且名字用字位于第 2 至 6 位的七言答句获采纳。主持人指定以「春」首尾相接。允许重试，每次最多输出 12,288 个 token。英文字幕另译。席位与画像仅供示意，原婚礼智能体未参赛，联诗不计入榜单。

## English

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
