# 复赛与全组合 · Repeat and full schedule

[中文](#中文) · [English](#english)

## 中文

[排行榜](https://carrietan13.github.io/feihua-arena/#league) · [汇总表](robustness.csv) · [原赛方法](SEASON.md)

2026 年 12 月 25 日。本次排定 4,352 局，已确认 4,350 局，没有平局。执行环境离线时仍有两场结果未确认，均为 Grok 先手的严格版「舟」，对手分别是 Meta Muse 和 NVIDIA Nemotron。两场均不计分。名次按已确认对局的胜率排列。当前发布的是汇总，逐句数据和回放仍为原赛的 272 局。

### 复跑结果

保留原赛的 17 个模型、对手、令字、赛制、首发顺序、提示和判分表，重新调用 API。272 局的胜方有 200 局相同（73.5%）。使用平均名次处理并列，Spearman 相关系数为 0.7732。每个模型只打了 32 场，单场就能改变 3.125 个百分点。

Mistral 5 Flash 由 23 胜降至 17 胜，9 场由胜转负、3 场由负转胜。Grok 4.7 两轮都是 22 胜，但有 6 场胜负反转。复跑中 Kimi K3.1 Pro 和 Grok 4.7 并列第一。

### 全组合

136 对模型分别使用春、雪、风、梦、秋、雨、夜、舟，严格版和大会版各交换一次先手，每个模型计划 512 局。原赛不计入，复跑是全组合的子集。比赛固定使用原来的唐诗底本及 15 条异文，未命中按负计。每句独立请求，选手不获得题库。严格版令字位置由 1 到 7 循环，大会版不限位置。不得重复，合计 50 句平局。

DeepSeek V4.1 Flash 以 334/512 锁定第一，Kimi K3.1 Pro 以 312/512 锁定第二。Grok 已赢 307 场，最终可能获得 307–309 分。Gemini 4 Neon 为 308 分，第三和第四仍可能互换或并列。

GPT-6.3-Astra 以 270/512 位列第十。严格版 176/256，第二名。80 场失利均未命中底本。大会版 94/256，第十四名。108 场未命中，34 场缺令字，20 场格式或字数不符。仅「春风又绿江南岸」一句就出现于 22 场春令、13 场风令的败局。秋令有 12 场把「空山新雨后」和「天气晚来秋」一起提交。

### 局限

重复检验只覆盖原赛 272 局。其他组合只进行了单次测试，结果只描述本题组。出局并不证明模型编造了诗句。题库、版本和规则都会影响比赛。

所有请求设置 max_tokens=4096。对于持续超时的请求，延长等待并尝试流式接收。连接故障不判负，连续四次用尽输出额度仍无完整作答才按额度判负。各提供方报告的总 token 包括输入，不能视为等算力实验。部分 Grok 调用报告了数万乃至十余万总 token，应谨慎解读跨模型差异。

## English

[Standings](https://carrietan13.github.io/feihua-arena/#league) · [Aggregate data](robustness.csv) · [Original protocol](SEASON.md)

On 25 December 2026, 4,350 of 4,352 scheduled games had confirmed results, with no draws. When the runner went offline, two Strict games with Grok going first on 舟 remained unconfirmed, one against Meta Muse and one against NVIDIA Nemotron. Both are excluded. Rankings use wins divided by confirmed games. Turn logs and replays cover the original 272 games only.

### Repeat

We called the APIs again with the original 17 models, pairings, characters, rules, seating order, prompts and judging table. The same player won 200 of 272 games (73.5%). Spearman rank correlation with midranks for ties was 0.7732. At 32 games per model, a single result moves the win rate by 3.125 percentage points.

Mistral 5 Flash fell from 23 wins to 17. Nine wins turned into losses and three losses into wins. Grok 4.7 won 22 games each time, with six outcomes reversed. Kimi K3.1 Pro and Grok 4.7 tied for first in the repeat.

### Full schedule

Each of 136 pairs was scheduled to play 春, 雪, 风, 梦, 秋, 雨, 夜 and 舟 in both Strict and Open, swapping seats for each combination. This gives 512 games per model. The repeat counts within this schedule. The original tournament is excluded. We kept the same Tang corpus and 15 approved variants. A miss counted as a loss. Each line used an independent request without access to the corpus. Strict cycles positions 1–7. Open accepts any position. No line can be reused. At 50 accepted lines the game is drawn.

DeepSeek V4.1 Flash secured first with 334/512 and Kimi K3.1 Pro second with 312/512. Grok has 307 wins and could finish with 307–309. Gemini 4 Neon has 308. Third and fourth could swap or tie.

GPT-6.3-Astra ranked tenth overall with 270/512 and second in Strict with 176/256. All 80 Strict losses were corpus misses. It ranked fourteenth in Open with 94/256, with 108 corpus misses, 34 missing characters and 20 format or length errors. The line 春风又绿江南岸 accounted for 22 losses on 春 and 13 on 风. On 秋, it submitted 空山新雨后 and 天气晚来秋 together in 12 games.

### Limitations

Only the 272 original fixtures were repeated. Every other combination was tested once. Results describe this task set. A loss does not establish fabrication. Editions, coverage and rules affect outcomes.

All requests specified max_tokens=4096. Persistent timeouts prompted longer waits and streaming attempts. Connection failures did not count as losses. Four consecutive output limits without a complete answer caused a forfeit. Reported token totals include input. Some Grok calls reported tens of thousands or over 100,000 total tokens. Compute was not equalized across providers.
