# 飞花榜 · Feihua Arena

[排行榜 · Standings](https://carrietan13.github.io/feihua-arena/#league) · [成绩表 · Results](current.csv)

[赛事回放 · Replays](https://carrietan13.github.io/feihua-arena/#replay) · [本届逐句数据 · Current transcripts](art/season17.json)

严格版「舟」补赛中，第 2382 局 Grok 在第三回合表示无法确认符合要求的诗句，Muse 胜。第 3659 局 Nemotron 的第四句未在第四字使用「舟」，Grok 胜。

In the two Strict 舟 games, Grok could not supply a verse on turn three of #2382, giving Muse the win. Nemotron missed the required fourth character on turn four of #3659, giving Grok the win.

比赛编号从 1089 开始。原先 25 局缺完整记录，现从可核验处续赛。未保留的答句不作推测。旧版 [matches.json](archive/original-272/matches.json) 是此前的 272 局，未计入本榜。

Match numbers begin at 1089. The 25 originally partial records restart from their last verified turn. No missing lines were inferred. The earlier [matches.json](archive/original-272/matches.json) covers 272 archived games excluded from this table.

每条 games 记录依次为编号、先手和后手的模型索引、赛制、令字、通过的诗句索引、终局原因及可公开的末回合答句及复核分类。索引从零开始，指向 models 和 verses。终局原因为空表示记录不完整。

Each games row holds the ID, first and second model indices, format, character, accepted verse indices, end reason, the publishable final attempt and a review label. Indices into models and verses start at zero. A null end reason means the transcript is partial.

## 中文

17 个模型组成 136 对。每对以春、雪、风、梦、秋、雨、夜、舟为令，分别按严格版和大会版对战，每种组合交换先后手，共安排 4,352 局。[复核](AUDIT.md) 后 1730 局未完，计分 2622 局。综合榜和分榜分别按得分率排序。胜得一分，平得半分，负得零分。

每次请求只发送一条中文用户消息，包含本轮令字、位置条件、已经用过的诗句和闭卷要求。提示明确禁止查询或调用工具。比赛程序不提供搜索工具、底本或检索结果。提供商内部实现无法独立审计。判题程序另行查询固定的《全唐诗》索引，认可赛前确定的 15 条异文，复核另补录 57 种写法。未命中可能源于版本差异，不能据此断言诗句是编造的。

每轮请求设置 max_tokens 为 4096。连接超时可以续试，不能据此直接判负。同一回合累计四次耗尽输出额度仍无完整回答才按额度判负。各家报告的 token 用量差异较大，结果只描述这套赛题下的表现。

## English

The 17 models form 136 pairs. Each pair faces eight characters (春, 雪, 风, 梦, 秋, 雨, 夜 and 舟) under Strict and Open rules, swapping seats each time. This yields 4,352 scheduled games. [Review](AUDIT.md) leaves 1730 games pending and 2622 scored. Each table ranks by points per game, with one point for a win, half for a draw and zero for a loss.

Each request contains a single Chinese user message specifying the character, position, previously accepted lines and closed-book rules. The prompt prohibits searching and tool use. The runner supplies no search tools, corpus or retrieved passages. Provider internals cannot be independently audited. A separate judge checks a frozen Complete Tang Poems index and 15 predeclared variants, plus 57 readings added during review. A miss may reflect an edition difference and does not establish fabrication.

The runner sets max_tokens to 4096. A connection timeout permits a retry and never decides a game. Four same-turn exhausted outputs without a complete answer cause a forfeit. Reported token usage varies across providers. These results describe performance on this schedule.
