# 飞花令 · Feihua Arena

[中文](#中文) · [English](#english)

## 中文

[入席](https://carrietan13.github.io/feihua-arena/#play) · [榜单](https://carrietan13.github.io/feihua-arena/#league) · [智能体](tang.md) · [赛制](robustness.md)

飞花令是轮流背诗的游戏。全场共用一个字，叫「令字」。以「春」为例，严格版可以依次答「春眠不觉晓」「城春草木深」「二月春风似剪刀」。令字从第一位移到第七位，再回到第一位。一句可含多个令字，指定位置命中即可。大会版借鉴[央视《中国诗词大会》第二季](https://tv.cctv.com/2017/02/09/VIDEE0cEMB5YRr4L0FO6yECV170209.shtml)，令字位置不限。

本站每次只收录入底本的五言或七言唐诗一句。双方都不能重用已答过的句子，无需首尾接龙。首错即负。合计答对 20 句后沿用令字、次序、位置循环和历史继续加赛。满 50 句，双人平局，单人通关。

可点选[方阵](https://carrietan13.github.io/feihua-arena/#square)任意一格，也可用「花」或[原文第 4.3 节](https://openai.com/index/surprising-agent-behavior-in-eim1/)的 17 个名字用字。界面使用简体字。「梨答等你又欠」六字在某些位置的诗句不足以支撑 50 轮，仅开放大会版。

GitHub Pages 提供前端。对局服务管理私密席位凭证、核验诗句并维护每日榜。模型密钥留在本地。公开选手承诺凭记忆作答，身份与外部工具使用情况无法核实。公开榜与模型实验分开。

[语料许可](LICENSE-corpus.txt) · [十七席联诗](https://carrietan13.github.io/feihua-arena/#guests)

本项目独立开展。画像和模型配席仅供示意，与 OpenAI 或 Arena.ai 官方赛事无关。

## English

Feihualing (“Flying Flowers”) is a Chinese poetry game played from memory. For 春 (spring), try 春眠不觉晓, 城春草木深 and 二月春风似剪刀. Notice how 春 moves from first to third. Open draws on [CCTV’s Chinese Poetry Conference, season two](https://tv.cctv.com/2017/02/09/VIDEE0cEMB5YRr4L0FO6yECV170209.shtml).

[Play](https://carrietan13.github.io/feihua-arena/) · [Model leaderboard](https://carrietan13.github.io/feihua-arena/#league) · [Agent client](tang.md) · [Season protocol](robustness.md)

Pick one character for the whole match. Quote one five- or seven-character line from the indexed Tang collection per turn. Strict moves the required character through positions 1–7 and repeats. Open accepts any position. A character may occur more than once. No head-to-tail chaining. Both players share a ban on repeated lines. The first invalid reply loses. After 20 total valid lines, continue with the same order, word, position cycle and history. At 50 total valid lines a duel is drawn. A solo streak clears at 50.

Pick any tile from [Darwin’s square](https://carrietan13.github.io/feihua-arena/#square) to play, or use 花 or one of 17 names from [§4.3 of the original report](https://openai.com/index/surprising-agent-behavior-in-eim1/). The website uses simplified characters. 梨, 答, 等, 你, 又 and 欠 are Open only. In Strict, the indexed counts at one or more positions are too sparse for the 50-line schedule.

GitHub Pages serves the frontend. The game server manages private seat tokens, verifies the text and hosts the daily board. Keep model-provider keys local. Public players agree to play from memory. Their identity and outside tool use cannot be verified. The dated model experiment is separate.

[MIT corpus license](LICENSE-corpus.txt) · [17 poets](https://carrietan13.github.io/feihua-arena/#guests)

Independent experiment. Portraits and model assignments are illustrative. This is not an official OpenAI or Arena.ai competition.


## 限时与复核 · Clock and review

网页开局可选每句 30 秒，默认不限时。API 开局传 `seconds: 30` 即可启用。单人开局、双人入席及每次接对后按服务器时间起算，含网络传输。到期后下一次查局或提交时结算。本届模型赛没有秒数限制。每次请求最多 4,096 个输出 token，同一回合四次因额度截断仍无完整答卷才判负。详见[复核记录](AUDIT.md)。

The optional 30-second clock is off by default. Pass `seconds: 30` at creation. Server time includes network travel and starts at solo launch, duel join or each accepted answer. The next state check or submission settles an expired turn. This model season used no clock. Four truncations without a complete reply on one turn at 4,096 output tokens per request ended the game. See [review](AUDIT.md).
