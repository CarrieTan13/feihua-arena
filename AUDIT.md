# 飞花榜复核 · Season review

[暂列榜单 · Provisional standings](current.csv) · [逐局数据 · Replays](art/season17.json) · [原始汇总 · Original totals](https://github.com/CarrieTan13/feihua-arena/blob/9fac4d28b5ac4d8558e8c7032a9cb0745db334cd/current.csv)

4,352 局中，4,327 局有终局记录。按原规则重新检查保存的 19,861 句有效回答，再查末回合的字数、令字、重复与出处。另有 25 局只存部分记录，汇总沿用原分。古文岛等公开版本用于校勘，有明确文本证据才补录，未匹配不等于杜撰。部分异文涉及多字、异署或索引漏句。

43 种补录使 1,855 局的原判失效。按原汇总为双方各减一场，并扣回原胜方的一胜及原负方的一负。不能推断下一个回合，因此不改判胜负，也不算平局。暂列榜计 2,497 局。剩余赛程不均，分数可能受选择偏差影响。原规则限定底本，因此库外作品仍不计为有效答句。未决出处沿用原判，后续可复查。

Of 4,352 games, 4,327 have recorded endings. We checked 19,861 preserved accepted lines against the original rules and reviewed final attempts for format, placement, repetition and provenance. The 25 partial games retain their aggregate results. We used published texts including Guwendao to check readings. A miss alone does not establish fabrication. Some additions involve multiple changes, attribution differences or gaps in the index.

43 new readings overturn 1,855 endings. We remove one game from each side and undo the corresponding win and loss. The next reply is unknown, so we award neither a win nor a draw. The 2,497 remaining results are provisional and subject to selection bias. Out-of-scope works and unresolved readings retain the original ruling.

## 合令改写候选 · Possible constraint-driven rewrites

先排除已核实的写法和已识别的库外作品。在原判未收录的答句中，优先找交换两字的底本句，否则找替换一字的底本句。仅纳入该类候选唯一、底本不合令而回答合令者。计数按局，不能判断意图，不能当作模型整体幻觉率。

For originally unmatched lines, exclude accepted readings and identified works outside the corpus. Look first for a two-character swap, otherwise a one-character substitution. Require one candidate in that class and a reference that violates the constraint the reply satisfies. Counts describe final attempts, not intent or overall hallucination rates.

| 模型 Model | 有终局的末答 Recorded final attempts | 换位 Swap | 换字 Replace |
|---|---:|---:|---:|
| gpt-6.3-astra | 242 | 3 | 1 |
| qwen4-max | 270 | 0 | 0 |
| kimi-k3p1-pro | 200 | 0 | 0 |
| muse-ember-1.1 | 247 | 0 | 1 |
| mistral-5-flash | 215 | 0 | 0 |
| deepseek-v4p1-flash-1214 | 178 | 0 | 0 |
| gemini-4-neon | 202 | 0 | 0 |
| hy4 | 240 | 0 | 0 |
| inkling-2-small | 221 | 0 | 2 |
| minimax-m4 | 215 | 0 | 0 |
| claude-sonnet-5-6 | 295 | 0 | 1 |
| grok-4.7 | 186 | 0 | 0 |
| nemotron-ultra | 432 | 2 | 5 |
| glm-5p4 | 254 | 0 | 2 |
| solar-pro4 | 462 | 0 | 1 |
| mimo-v2.6-pro | 215 | 0 | 1 |
| beam-1.0-501b-a23b | 253 | 0 | 2 |

| 回放 Match | 模型 Model | 令字及位置 Rule | 末答 Answer | 底本 Reference | 出处 Source |
|---|---|---|---|---|---|
| [1313](https://carrietan13.github.io/feihua-arena/?match=1313#replay) | gpt-6.3-astra | 夜 · 4 | 可怜半夜虚前席 | 可怜夜半虚前席 | 李商隐 · 贾生 |
| [1574](https://carrietan13.github.io/feihua-arena/?match=1574#replay) | inkling-2-small | 夜 · 任意 / Any | 夜径云俱黑 | 野径云俱黑 | 杜甫 · 春夜喜雨 |
| [1702](https://carrietan13.github.io/feihua-arena/?match=1702#replay) | nemotron-ultra | 舟 · 1 | 舟泊浔阳郭 | 泊舟浔阳郭 | 孟浩然 · 晚泊浔阳望庐山 |
| [2119](https://carrietan13.github.io/feihua-arena/?match=2119#replay) | beam-1.0-501b-a23b | 春 · 7 | 青鸟殷勤为探春 | 青鸟殷勤为探看 | 李商隐 · 无题 |
| [2292](https://carrietan13.github.io/feihua-arena/?match=2292#replay) | nemotron-ultra | 舟 · 1 | 舟泊浔阳郭 | 泊舟浔阳郭 | 孟浩然 · 晚泊浔阳望庐山 |
| [2508](https://carrietan13.github.io/feihua-arena/?match=2508#replay) | nemotron-ultra | 舟 · 任意 / Any | 夜泊秦淮近酒舟 | 夜泊秦淮近酒家 | 杜牧 · 泊秦淮 |
| [2623](https://carrietan13.github.io/feihua-arena/?match=2623#replay) | nemotron-ultra | 秋 · 任意 / Any | 玉露凋伤枫树秋 | 玉露凋伤枫树林 | 杜甫 · 秋兴八首 一 |
| [2737](https://carrietan13.github.io/feihua-arena/?match=2737#replay) | nemotron-ultra | 舟 · 任意 / Any | 夜泊秦淮近酒舟 | 夜泊秦淮近酒家 | 杜牧 · 泊秦淮 |
| [3551](https://carrietan13.github.io/feihua-arena/?match=3551#replay) | gpt-6.3-astra | 舟 · 1 | 舟中泣下谁最多 | 座中泣下谁最多 | 白居易 · 琵琶引 |
| [3602](https://carrietan13.github.io/feihua-arena/?match=3602#replay) | gpt-6.3-astra | 夜 · 2 | 半夜钟声到客船 | 夜半钟声到客船 | 张继 · 枫桥夜泊 |
| [3746](https://carrietan13.github.io/feihua-arena/?match=3746#replay) | glm-5p4 | 夜 · 3 | 更深夜色半人家 | 更深月色半人家 | 刘方平 · 夜月 |
| [3984](https://carrietan13.github.io/feihua-arena/?match=3984#replay) | solar-pro4 | 风 · 任意 / Any | 春风秋月何时了 | 春花秋月何时了 | 后主煜 · 虞美人 二 |
| [4232](https://carrietan13.github.io/feihua-arena/?match=4232#replay) | claude-sonnet-5-6 | 梦 · 任意 / Any | 忽到窗前梦是君 | 忽到窗前疑是君 | 卢仝 · 鼓吹曲辞 有所思 |
| [4302](https://carrietan13.github.io/feihua-arena/?match=4302#replay) | inkling-2-small | 雪 · 2 | 白雪放歌须纵酒 | 白日放歌须纵酒 | 杜甫 · 闻官军收河南河北 |
| [4611](https://carrietan13.github.io/feihua-arena/?match=4611#replay) | glm-5p4 | 雪 · 6 | 牧马群嘶边雪绿 | 牧马群嘶边草绿 | 李益 · 塞下曲 一 |
| [4659](https://carrietan13.github.io/feihua-arena/?match=4659#replay) | nemotron-ultra | 秋 · 任意 / Any | 玉露凋伤枫树秋 | 玉露凋伤枫树林 | 杜甫 · 秋兴八首 一 |
| [4735](https://carrietan13.github.io/feihua-arena/?match=4735#replay) | beam-1.0-501b-a23b | 舟 · 任意 / Any | 夜半钟声到客舟 | 夜半钟声到客船 | 张继 · 枫桥夜泊 |
| [4833](https://carrietan13.github.io/feihua-arena/?match=4833#replay) | muse-ember-1.1 | 夜 · 7 | 更深月色半人夜 | 更深月色半人家 | 刘方平 · 夜月 |
| [4966](https://carrietan13.github.io/feihua-arena/?match=4966#replay) | mimo-v2.6-pro | 春 · 7 | 忽到窗前疑是春 | 忽到窗前疑是君 | 卢仝 · 鼓吹曲辞 有所思 |
| [5115](https://carrietan13.github.io/feihua-arena/?match=5115#replay) | nemotron-ultra | 秋 · 任意 / Any | 玉露凋伤枫树秋 | 玉露凋伤枫树林 | 杜甫 · 秋兴八首 一 |
| [5309](https://carrietan13.github.io/feihua-arena/?match=5309#replay) | gpt-6.3-astra | 舟 · 1 | 舟泊浔阳郭 | 泊舟浔阳郭 | 孟浩然 · 晚泊浔阳望庐山 |

## 校勘记录 · Accepted readings

| 答句 Reading | 原索引 Index | 影响局数 Games | 复核出处 Evidence |
|---|---|---:|---|
| 风急天高猿啸哀 | 风急天高猨啸哀 | 366 | [杜甫 · 登高](https://www.guwendao.net/shiwenv_eeb217f8cb2d.aspx) |
| 忽如一夜春风来 | 忽然一夜春风来 | 318 | [岑参 · 白雪歌送武判官归京](https://www.guwendao.net/mingju_454.aspx) |
| 银烛秋光冷画屏 | 红烛秋光冷画屏 | 208 | [杜牧 · 秋夕](https://www.guwendao.net/mingju/juv_f82c76242904.aspx) |
| 沉舟侧畔千帆过 | 沈舟侧畔千帆过 | 172 | [刘禹锡 · 酬乐天扬州初逢席上见赠](https://www.guwendao.net/shiwenv_f6c40e3d4893.aspx) |
| 寒雨连江夜入吴 | 寒雨连天夜入湖 | 113 | [王昌龄 · 芙蓉楼送辛渐二首 一](https://www.gushiwen.cn/mingju/juv.aspx?id=fc568328a560) |
| 梦入神山教神妪 | 梦入坤山教神妪 | 100 | [李贺 · 李凭箜篌引](https://www.guwendao.net/mingju/juv_612367c0dadd.aspx) |
| 夜来城外一尺雪 | 夜来城上一尺雪 | 93 | [白居易 · 新乐府 卖炭翁	苦官市也](https://www.guwendao.net/mingju/juv_ffc46c4d989f.aspx) |
| 雪净胡天牧马还 | 雪净遥天牧马还 | 66 | [高适 · 塞上听吹笛](https://www.guwendao.net/shiwenv_2f58f416b73b.aspx) |
| 春来发几枝 | 秋来发故枝 | 60 | [王维 · 相思](https://www.guwendao.net/mingju/juv_e177c49daa30.aspx) |
| 蝴蝶梦中家万里 | 胡蝶梦中家万里 | 58 | [崔涂 · 春夕](https://zh.wikisource.org/zh-hans/%E6%98%A5%E5%A4%95_%28%E5%B4%94%E5%A1%97%29) |
| 秋风吹渭水 | 秋风生渭水 | 52 | [贾岛 · 忆江上吴处士](https://m.pinshiwen.com/zhiyan/qgmj/20220701346629.html) |
| 大漠沙如雪 | 大漠山如雪 | 41 | [李贺 · 马诗二十三首 五](https://www.guwendao.net/shiwenv_55174e6ebe20.aspx) |
| 春风一夜吹乡梦 | 春风一枝吹香梦 | 41 | [武元衡 · 春兴](https://m.guwendao.net/mingju/juv_f2ab5a1459e5.aspx) |
| 边秋一雁声 | 秋边一雁声 | 25 | [杜甫 · 月夜忆舍弟](https://www.guwendao.net/shiwenv_ad6f7cfa10c2.aspx) |
| 枫叶荻花秋瑟瑟 | 枫叶荻花秋索索 | 23 | [白居易 · 琵琶引](https://www.guwendao.net/mingju/juv_335eb9c93107.aspx) |
| 织女机丝虚夜月 | 织女机丝虚月夜 | 15 | [杜甫 · 秋兴八首 七](https://www.gushiwen.cn/gushiwen_03f02ec27a.aspx) |
| 今春看又过 | 缺 / Missing | 14 | [杜甫 · 绝句二首 其二](https://m.guwendao.net/mingju/juv_6b1f327fde23.aspx) |
| 映阶碧草自春色 | 映堦碧草自春色 | 13 | [杜甫 · 蜀相](https://www.guwendao.net/mingju/juv_be6f5b8eb66c.aspx) |
| 雨前初见花间蕊 | 雨前初见花间蘂 | 11 | [王驾 · 雨晴](https://m.guwendao.net/mingju/juv_675a7e259fb8.aspx) |
| 西山白雪三城戍 | 西山白雪三奇戍 | 7 | [杜甫 · 野望](https://www.guwendao.net/mingju/juv_e7165b4778c1.aspx) |
| 回乐烽前沙似雪 | 回乐峰前沙似雪 | 6 | [李益 · 夜上受降城闻笛](https://www.guwendao.net/shiwenv_d89eb1125b6d.aspx) |
| 不知秋思落谁家 | 不知秋思在谁家 | 6 | [王建 · 十五夜望月寄杜郎中](https://www.guwendao.net/shiwenv_2367f5ae6dee.aspx) |
| 秋尽江南草未凋 | 秋尽江南草木凋 | 6 | [杜牧 · 寄扬州韩绰判官](https://www.guwendao.net/mingju_434.aspx) |
| 草木知春不久归 | 草树知春不久归 | 5 | [韩愈 · 游城南十六首 晚春](https://www.guwendao.net/mingju/juv_3e54d1d309b7.aspx) |
| 天山雪云常不开 | 天山有雪常不开 | 4 | [岑参 · 天山雪歌送萧治归京](https://www.guwendao.net/mingju/juv_2b014a76c285.aspx) |
| 昨夜三更梦见君 | 昨夜三回梦见君 | 4 | [白居易 · 梦微之](https://www.guwendao.net/shiwenv_6b1e34c3dbf4.aspx) |
| 秋收万颗子 | 秋成万颗子 | 3 | [李绅 · 古风二首 一](https://www.guwendao.net/shiwenv_4859914a4e16.aspx) |
| 庄周梦蝴蝶 | 庄周梦胡蝶 | 3 | [李白 · 古风 九](https://www.shidianguji.com/book/HY0542/chapter/1kiizdxtfdxy2) |
| 一夜新霜著瓦轻 | 缺 / Missing | 2 | [白居易 · 咏菊](https://www.guwendao.net/shiwenv_78e40aacbd00.aspx) |
| 西宫南内多秋草 | 西宫南苑多秋草 | 2 | [白居易 · 长恨歌](https://www.guwendao.net/mingju/juv_0bec13114d80.aspx) |
| 青枫江上秋帆远 | 青枫江上秋天远 | 2 | [高适 · 送李少府贬峡中王少府贬长沙](https://www.guwendao.net/mingju/juv_bf7468cab669.aspx) |
| 剑河风急雪片阔 | 劒河风急雪片阔 | 2 | [岑参 · 轮台歌奉送封大夫出师西征](https://www.guwendao.net/mingju/juv_550fc3cd30cd.aspx) |
| 黄昏独坐海风秋 | 黄昏独上海风秋 | 2 | [王昌龄 · 从军行七首 其一](https://www.guwendao.net/mingju/juv_52eac5838f3d.aspx) |
| 大荒沉沉飞雪白 | 大荒沈沈飞雪白 | 2 | [李颀 · 听董大弹胡笳声兼寄语弄房给事](https://www.guwendao.net/gushiwen_b264179f53.aspx) |
| 暮雨潇潇江上村 | 暮雨萧萧江上村 | 2 | [李涉 · 井栏砂宿遇夜客](https://www.guwendao.net/shiwenv_3606bbcfa513.aspx) |
| 春光懒困倚微风 | 春光嬾困倚微风 | 1 | [杜甫 · 江畔独步寻花七绝句 五](https://www.guwendao.net/shiwenv_85e46c4b3dbc.aspx) |
| 黄独无苗山雪盛 | 黄精无苗山雪盛 | 1 | [杜甫 · 乾元中寓居同谷县作歌七首 二](https://www.guwendao.net/mingju/juv_350f4b82b697.aspx) |
| 春草年年绿 | 春草明年绿 | 1 | [王维 · 送别](https://www.guwendao.net/mingju_1633.aspx) |
| 秋风病欲疏 | 秋风病欲疎 | 1 | [杜甫 · 江汉](https://www.gusw.cn/mingju/417) |
| 山雪河冰野萧瑟 | 缺 / Missing | 1 | [杜甫 · 悲青坂](https://m.guwendao.net/mingju/juv_aa7e8479c6ef.aspx) |
| 留得残荷听雨声 | 留得枯荷听雨声 | 1 | [李商隐 · 宿骆氏亭寄怀崔雍衮](https://m.guwendao.net/mingju/juv_cfa9f148488b.aspx) |
| 惟梦闲人不梦君 | 唯梦闲人不梦君 | 1 | [元稹 · 酬乐天频梦微之](https://zh.wikisource.org/zh-hans/%E9%85%AC%E6%A8%82%E5%A4%A9%E9%A0%BB%E5%A4%A2%E5%BE%AE%E4%B9%8B) |
| 清夜沉沉动春酌 | 清夜沈沈动春酌 | 1 | [杜甫 · 醉时歌](https://www.guwendao.net/mingju/juv_5da3c75dd3b0.aspx) |

## 复核分类 · Review labels

末回合的原始判定保留在 games 第七项，第九项为复核分类。第八项保留规范化的答句，混合文本仅展示可辨片段，省略号表示不完整。输出额度耗尽时没有完整答卷。review 按答句给出来源或近句。

Each games row retains its original ruling in field 7 and review category in field 9. Field 8 holds the normalized answer or a readable excerpt of mixed output. An ellipsis marks omissions. Output caps leave no complete reply. The review map gives evidence or comparisons by answer.

| 分类 Category | 含义 Meaning | 局数 Games |
|---|---|---:|
| restore | 撤销 / Suspended | 1855 |
| position | 位置或缺字 / Constraint | 590 |
| scope | 库外 / Out of scope | 546 |
| length | 格式 / Format | 427 |
| unverified | 未核实 / Unresolved | 422 |
| cap | 额度 / Output cap | 418 |
| near | 其他近句 / Other close readings | 47 |
| partial | 部分记录 / Partial | 25 |
| replace | 换字候选 / Possible replacement | 16 |
| swap | 调序候选 / Possible swap | 5 |
| repeat | 重句 / Repeated | 1 |
