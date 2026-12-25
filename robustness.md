# 飞花令 · 复赛与全组合

[排行榜](https://carrietan13.github.io/feihua-arena/#league) · [汇总表](robustness.csv) · [原赛方法](SEASON.md)

2026 年 12 月 25 日。本次排定 4,352 局，已确认 4,350 局，没有平局。执行环境离线时仍有两场结果未确认，均为 Grok 先手的严格版「舟」，对手分别是 Meta Muse 和 NVIDIA Nemotron。两场均不计分。名次按已确认对局的胜率排列。当前发布的是汇总，逐句数据和回放仍为原赛的 272 局。

## 复跑结果

保留原赛的 17 个模型、对手、令字、赛制、首发顺序、提示和判分表，重新调用 API。272 局的胜方有 200 局相同（73.5%）。使用平均名次处理并列，Spearman 相关系数为 0.7732。每个模型只打了 32 场，单场就能改变 3.125 个百分点。

Mistral 5 Flash 由 23 胜降至 17 胜，9 场由胜转负、3 场由负转胜。Grok 4.7 两轮都是 22 胜，但有 6 场胜负反转。复跑中 Kimi K3.1 Pro 和 Grok 4.7 并列第一。

## 全组合

136 对模型分别使用春、雪、风、梦、秋、雨、夜、舟，严格版和大会版各交换一次先手，每个模型计划 512 局。原赛不计入，复跑是全组合的子集。比赛固定使用原来的唐诗底本及 15 条异文，未命中按负计。每句独立请求，选手不获得题库。严格版令字位置由 1 到 7 循环，大会版不限位置。不得重复，合计 50 句平局。

DeepSeek V4.1 Flash 以 334/512 锁定第一，Kimi K3.1 Pro 以 312/512 锁定第二。Grok 已赢 307 场，最终可能获得 307–309 分。Gemini 4 Neon 为 308 分，第三和第四仍可能互换或并列。

GPT-6.3-Astra 以 270/512 位列第十。严格版 176/256，第二名。80 场失利均未命中底本。大会版 94/256，第十四名。108 场未命中，34 场缺令字，20 场格式或字数不符。仅「春风又绿江南岸」一句就出现于 22 场春令、13 场风令的败局。秋令有 12 场把「空山新雨后」和「天气晚来秋」一起提交。

## 局限

重复检验只覆盖原赛 272 局。其他组合只进行了单次测试，结果只描述本题组。出局并不证明模型编造了诗句。题库、版本和规则都会影响比赛。

所有请求设置 max_tokens=4096。对于持续超时的请求，延长等待并尝试流式接收。连接故障不判负，连续四次用尽输出额度仍无完整作答才按额度判负。各提供方报告的总 token 包括输入，不能视为等算力实验。部分 Grok 调用报告了数万乃至十余万总 token，应谨慎解读跨模型差异。

## English summary

The [aggregate table](robustness.csv) covers 4,350 confirmed results out of 4,352 fixtures. Two Grok games remain unconfirmed and unscored. Each of 136 pairs played eight characters, two formats and both seat orders. The original games are excluded. The repeat is included. The same winner recurred in 200 of the 272 original fixtures, with Spearman rank correlation 0.7732. DeepSeek and Kimi have secured first and second. Astra ranked second in Strict and fourteenth in Open. All requests specified the same token parameter, but total reported usage varied widely. Replays and turn-level files on this site still cover only the original 272 games.
