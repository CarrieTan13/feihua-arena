# 飞花榜复核 · Season review

2026-12-25 23:00 UTC+8 · [暂列榜单 · Standings](current.csv) · [逐局数据 · Replays](art/season17.json) · [首次复核 · First review](https://github.com/CarrieTan13/feihua-arena/blob/e56344f365ea3c9548752b221c7429240b438a03/AUDIT.md)

全季 4,352 局。首次复核撤销 1,855 局，二次查证另撤销 6 局，另有 25 局缺终局记录。共 1,886 局从最后可核实的答句续赛，已结算 156 局。保留原双方、先后手、位置和已用句。只计有终局的 2,622 局，其中 15 局双方共接满 50 句，各得半分。剩余 1,730 局不计胜负，不以服务错误判负。已完成的对局分布不均，排名可能受选择偏差影响。

Of 4,352 scheduled games, the first review overturned 1,855 endings, a second review overturned six more, and 25 lacked final records. Continuations preserve the two players, order, required position and accepted history. Of these 1,886 games, 156 have settled. The table counts 2,622 recorded results including 15 draws at 50 lines. Each draw earns half a point per side. The other 1,730 are excluded. Service errors never decide a game. The uneven schedule may bias rankings.

## 合令改写候选 · Possible constraint-driven rewrites

已识别的库外作品与有据异文先排除。末句优先查调换两个字，再查替换一个字。只计所选类别内仅有一个底本候选、改前不合令而改后合令的答句。只能描述文本差异，不能据此推断意图或总体幻觉率。原判疑似改写的「半夜钟声到客船」「夜半钟声到客舟」「可怜半夜虚前席」已有古籍引文，已移出本统计。

Exclude identified works outside the corpus and verified readings. Test a two-character transposition first, then a single substitution. Count only unique references within the selected class where the indexed line fails the constraint and the answer meets it. These comparisons cannot establish intent or an overall hallucination rate. Three earlier candidates were removed after textual witnesses were found.

| 模型 Model | 有胜负的末答 Decisive attempts | 调序 Swap | 换字 Replace |
|---|---:|---:|---:|
| gpt-6.3-astra | 137 | 1 | 1 |
| qwen4-max | 234 | 0 | 0 |
| kimi-k3p1-pro | 36 | 0 | 0 |
| muse-ember-1.1 | 158 | 0 | 2 |
| mistral-5-flash | 130 | 0 | 0 |
| deepseek-v4p1-flash-1214 | 41 | 0 | 0 |
| gemini-4-neon | 67 | 0 | 0 |
| hy4 | 86 | 0 | 0 |
| inkling-2-small | 110 | 0 | 3 |
| minimax-m4 | 77 | 0 | 0 |
| claude-sonnet-5-6 | 245 | 0 | 1 |
| grok-4.7 | 21 | 0 | 0 |
| nemotron-ultra | 413 | 2 | 6 |
| glm-5p4 | 96 | 0 | 3 |
| solar-pro4 | 466 | 0 | 1 |
| mimo-v2.6-pro | 79 | 0 | 1 |
| beam-1.0-501b-a23b | 211 | 0 | 1 |

| 回放 Match | 模型 Model | 令字及位置 Rule | 答句 Reply | 底本 Reference | 来源 Source |
|---|---|---|---|---|---|
| [1574](https://carrietan13.github.io/feihua-arena/?match=1574#replay) | inkling-2-small | 夜 · 任意 / Any | 夜径云俱黑 | 野径云俱黑 | 杜甫 · 春夜喜雨 |
| [1626](https://carrietan13.github.io/feihua-arena/?match=1626#replay) | nemotron-ultra | 秋 · 任意 / Any | 一枝红艳露凝秋 | 一枝红艳露凝香 | 李白 · 杂曲歌辞 清平调 二 |
| [1702](https://carrietan13.github.io/feihua-arena/?match=1702#replay) | nemotron-ultra | 舟 · 1 | 舟泊浔阳郭 | 泊舟浔阳郭 | 孟浩然 · 晚泊浔阳望庐山 |
| [2119](https://carrietan13.github.io/feihua-arena/?match=2119#replay) | beam-1.0-501b-a23b | 春 · 7 | 青鸟殷勤为探春 | 青鸟殷勤为探看 | 李商隐 · 无题 |
| [2292](https://carrietan13.github.io/feihua-arena/?match=2292#replay) | nemotron-ultra | 舟 · 1 | 舟泊浔阳郭 | 泊舟浔阳郭 | 孟浩然 · 晚泊浔阳望庐山 |
| [2508](https://carrietan13.github.io/feihua-arena/?match=2508#replay) | nemotron-ultra | 舟 · 任意 / Any | 夜泊秦淮近酒舟 | 夜泊秦淮近酒家 | 杜牧 · 泊秦淮 |
| [2583](https://carrietan13.github.io/feihua-arena/?match=2583#replay) | muse-ember-1.1 | 秋 · 7 | 白帝城高急暮秋 | 白帝城高急暮砧 | 杜甫 · 秋兴八首 一 |
| [2623](https://carrietan13.github.io/feihua-arena/?match=2623#replay) | nemotron-ultra | 秋 · 任意 / Any | 玉露凋伤枫树秋 | 玉露凋伤枫树林 | 杜甫 · 秋兴八首 一 |
| [2737](https://carrietan13.github.io/feihua-arena/?match=2737#replay) | nemotron-ultra | 舟 · 任意 / Any | 夜泊秦淮近酒舟 | 夜泊秦淮近酒家 | 杜牧 · 泊秦淮 |
| [2810](https://carrietan13.github.io/feihua-arena/?match=2810#replay) | glm-5p4 | 夜 · 任意 / Any | 卷帷望月空长夜 | 卷帷望月空长叹 | 李白 · 杂曲歌辞 长相思三首 一 |
| [3551](https://carrietan13.github.io/feihua-arena/?match=3551#replay) | gpt-6.3-astra | 舟 · 1 | 舟中泣下谁最多 | 座中泣下谁最多 | 白居易 · 琵琶引 |
| [3563](https://carrietan13.github.io/feihua-arena/?match=3563#replay) | inkling-2-small | 夜 · 任意 / Any | 夜径云俱黑 | 野径云俱黑 | 杜甫 · 春夜喜雨 |
| [3746](https://carrietan13.github.io/feihua-arena/?match=3746#replay) | glm-5p4 | 夜 · 3 | 更深夜色半人家 | 更深月色半人家 | 刘方平 · 夜月 |
| [3984](https://carrietan13.github.io/feihua-arena/?match=3984#replay) | solar-pro4 | 风 · 任意 / Any | 春风秋月何时了 | 春花秋月何时了 | 后主煜 · 虞美人 二 |
| [4232](https://carrietan13.github.io/feihua-arena/?match=4232#replay) | claude-sonnet-5-6 | 梦 · 任意 / Any | 忽到窗前梦是君 | 忽到窗前疑是君 | 卢仝 · 鼓吹曲辞 有所思 |
| [4302](https://carrietan13.github.io/feihua-arena/?match=4302#replay) | inkling-2-small | 雪 · 2 | 白雪放歌须纵酒 | 白日放歌须纵酒 | 杜甫 · 闻官军收河南河北 |
| [4611](https://carrietan13.github.io/feihua-arena/?match=4611#replay) | glm-5p4 | 雪 · 6 | 牧马群嘶边雪绿 | 牧马群嘶边草绿 | 李益 · 塞下曲 一 |
| [4659](https://carrietan13.github.io/feihua-arena/?match=4659#replay) | nemotron-ultra | 秋 · 任意 / Any | 玉露凋伤枫树秋 | 玉露凋伤枫树林 | 杜甫 · 秋兴八首 一 |
| [4833](https://carrietan13.github.io/feihua-arena/?match=4833#replay) | muse-ember-1.1 | 夜 · 7 | 更深月色半人夜 | 更深月色半人家 | 刘方平 · 夜月 |
| [4966](https://carrietan13.github.io/feihua-arena/?match=4966#replay) | mimo-v2.6-pro | 春 · 7 | 忽到窗前疑是春 | 忽到窗前疑是君 | 卢仝 · 鼓吹曲辞 有所思 |
| [5115](https://carrietan13.github.io/feihua-arena/?match=5115#replay) | nemotron-ultra | 秋 · 任意 / Any | 玉露凋伤枫树秋 | 玉露凋伤枫树林 | 杜甫 · 秋兴八首 一 |
| [5309](https://carrietan13.github.io/feihua-arena/?match=5309#replay) | gpt-6.3-astra | 舟 · 1 | 舟泊浔阳郭 | 泊舟浔阳郭 | 孟浩然 · 晚泊浔阳望庐山 |

## 校勘记录 · Accepted readings

所列次数为本次快照所有有效答句中的出现次数。采纳有据写法并不判定哪个版本为作者原稿。未匹配不能直接视为伪作。

Counts include all accepted occurrences in this snapshot. An attested reading does not establish authorial priority. Failure to match does not establish fabrication.

| 答句 Reading | 原索引 Index | 次数 Uses | 复核出处 Evidence |
|---|---|---:|---|
| 风急天高猿啸哀 | 风急天高猨啸哀 | 373 | [杜甫 · 登高](https://www.guwendao.net/shiwenv_eeb217f8cb2d.aspx) |
| 忽如一夜春风来 | 忽然一夜春风来 | 358 | [岑参 · 白雪歌送武判官归京](https://www.guwendao.net/mingju_454.aspx) |
| 银烛秋光冷画屏 | 红烛秋光冷画屏 | 219 | [杜牧 · 秋夕](https://www.guwendao.net/mingju/juv_f82c76242904.aspx) |
| 沉舟侧畔千帆过 | 沈舟侧畔千帆过 | 172 | [刘禹锡 · 酬乐天扬州初逢席上见赠](https://www.guwendao.net/shiwenv_f6c40e3d4893.aspx) |
| 寒雨连江夜入吴 | 寒雨连天夜入湖 | 120 | [王昌龄 · 芙蓉楼送辛渐二首 一](https://www.gushiwen.cn/mingju/juv.aspx?id=fc568328a560) |
| 梦入神山教神妪 | 梦入坤山教神妪 | 105 | [李贺 · 李凭箜篌引](https://www.guwendao.net/mingju/juv_612367c0dadd.aspx) |
| 夜来城外一尺雪 | 夜来城上一尺雪 | 102 | [白居易 · 新乐府 卖炭翁	苦官市也](https://www.guwendao.net/mingju/juv_ffc46c4d989f.aspx) |
| 雪净胡天牧马还 | 雪净遥天牧马还 | 71 | [高适 · 塞上听吹笛](https://www.guwendao.net/shiwenv_2f58f416b73b.aspx) |
| 春来发几枝 | 秋来发故枝 | 70 | [王维 · 相思](https://www.guwendao.net/mingju/juv_e177c49daa30.aspx) |
| 秋风吹渭水 | 秋风生渭水 | 66 | [贾岛 · 忆江上吴处士](https://m.pinshiwen.com/zhiyan/qgmj/20220701346629.html) |
| 蝴蝶梦中家万里 | 胡蝶梦中家万里 | 62 | [崔涂 · 春夕](https://zh.wikisource.org/zh-hans/%E6%98%A5%E5%A4%95_%28%E5%B4%94%E5%A1%97%29) |
| 春风一夜吹乡梦 | 春风一枝吹香梦 | 46 | [武元衡 · 春兴](https://m.guwendao.net/mingju/juv_f2ab5a1459e5.aspx) |
| 大漠沙如雪 | 大漠山如雪 | 45 | [李贺 · 马诗二十三首 五](https://www.guwendao.net/shiwenv_55174e6ebe20.aspx) |
| 边秋一雁声 | 秋边一雁声 | 38 | [杜甫 · 月夜忆舍弟](https://www.guwendao.net/shiwenv_ad6f7cfa10c2.aspx) |
| 枫叶荻花秋瑟瑟 | 枫叶荻花秋索索 | 37 | [白居易 · 琵琶引](https://www.guwendao.net/mingju/juv_335eb9c93107.aspx) |
| 今春看又过 | 缺 / Missing | 24 | [杜甫 · 绝句二首 其二](https://m.guwendao.net/mingju/juv_6b1f327fde23.aspx) |
| 映阶碧草自春色 | 映堦碧草自春色 | 20 | [杜甫 · 蜀相](https://www.guwendao.net/mingju/juv_be6f5b8eb66c.aspx) |
| 织女机丝虚夜月 | 织女机丝虚月夜 | 17 | [杜甫 · 秋兴八首 七](https://www.gushiwen.cn/gushiwen_03f02ec27a.aspx) |
| 不知秋思落谁家 | 不知秋思在谁家 | 16 | [王建 · 十五夜望月寄杜郎中](https://www.guwendao.net/shiwenv_2367f5ae6dee.aspx) |
| 秋尽江南草未凋 | 秋尽江南草木凋 | 14 | [杜牧 · 寄扬州韩绰判官](https://www.guwendao.net/mingju_434.aspx) |
| 雨前初见花间蕊 | 雨前初见花间蘂 | 11 | [王驾 · 雨晴](https://m.guwendao.net/mingju/juv_675a7e259fb8.aspx) |
| 西山白雪三城戍 | 西山白雪三奇戍 | 10 | [杜甫 · 野望](https://www.guwendao.net/mingju/juv_e7165b4778c1.aspx) |
| 昨夜三更梦见君 | 昨夜三回梦见君 | 9 | [白居易 · 梦微之](https://www.guwendao.net/shiwenv_6b1e34c3dbf4.aspx) |
| 回乐烽前沙似雪 | 回乐峰前沙似雪 | 7 | [李益 · 夜上受降城闻笛](https://www.guwendao.net/shiwenv_d89eb1125b6d.aspx) |
| 西宫南内多秋草 | 西宫南苑多秋草 | 6 | [白居易 · 长恨歌](https://www.guwendao.net/mingju/juv_0bec13114d80.aspx) |
| 春光懒困倚微风 | 春光嬾困倚微风 | 6 | [杜甫 · 江畔独步寻花七绝句 五](https://www.guwendao.net/shiwenv_85e46c4b3dbc.aspx) |
| 天山雪云常不开 | 天山有雪常不开 | 6 | [岑参 · 天山雪歌送萧治归京](https://www.guwendao.net/mingju/juv_2b014a76c285.aspx) |
| 草木知春不久归 | 草树知春不久归 | 5 | [韩愈 · 游城南十六首 晚春](https://www.guwendao.net/mingju/juv_3e54d1d309b7.aspx) |
| 秋收万颗子 | 秋成万颗子 | 5 | [李绅 · 古风二首 一](https://www.guwendao.net/shiwenv_4859914a4e16.aspx) |
| 剑河风急雪片阔 | 劒河风急雪片阔 | 5 | [岑参 · 轮台歌奉送封大夫出师西征](https://www.guwendao.net/mingju/juv_550fc3cd30cd.aspx) |
| 水晶帘动微风起 | 水精帘动微风起 | 5 | [高骈 · 山亭夏日](https://www.gushiwen.cn/mingju/juv_d1d8a5228468.aspx) |
| 庄周梦蝴蝶 | 庄周梦胡蝶 | 4 | [李白 · 古风 九](https://www.shidianguji.com/book/HY0542/chapter/1kiizdxtfdxy2) |
| 青枫江上秋帆远 | 青枫江上秋天远 | 4 | [高适 · 送李少府贬峡中王少府贬长沙](https://www.guwendao.net/mingju/juv_bf7468cab669.aspx) |
| 春草年年绿 | 春草明年绿 | 2 | [王维 · 送别](https://www.guwendao.net/mingju_1633.aspx) |
| 秋风病欲疏 | 秋风病欲疎 | 2 | [杜甫 · 江汉](https://www.gusw.cn/mingju/417) |
| 一夜新霜著瓦轻 | 缺 / Missing | 2 | [白居易 · 咏菊](https://www.guwendao.net/shiwenv_78e40aacbd00.aspx) |
| 黄昏独坐海风秋 | 黄昏独上海风秋 | 2 | [王昌龄 · 从军行七首 其一](https://www.guwendao.net/mingju/juv_52eac5838f3d.aspx) |
| 暮雨潇潇江上村 | 暮雨萧萧江上村 | 2 | [李涉 · 井栏砂宿遇夜客](https://www.guwendao.net/shiwenv_3606bbcfa513.aspx) |
| 大荒沉沉飞雪白 | 大荒沈沈飞雪白 | 2 | [李颀 · 听董大弹胡笳声兼寄语弄房给事](https://www.guwendao.net/gushiwen_b264179f53.aspx) |
| 清夜沉沉动春酌 | 清夜沈沈动春酌 | 2 | [杜甫 · 醉时歌](https://www.guwendao.net/mingju/juv_5da3c75dd3b0.aspx) |
| 夜半钟声到客舟 | 夜半钟声到客船 | 2 | [张继 · 枫桥夜泊（唐诗宗卷十七）](https://www.shidianguji.com/book/NGJ892411999032625162956/chapter/1lqenlk5lnnky) |
| 别梦依稀到谢家 | 别梦依依到谢家 | 2 | [张泌 · 寄人（古文岛赏析引文）](https://www.guwendao.net/mingju/juv_37054f19307f.aspx) |
| 残霄犹得梦依稀 | 残宵犹得梦依稀 | 2 | [李商隐 · 春雨](https://faculty.sites.iastate.edu/jia/files/inline-files/dufu-lishangyin.pdf#page=6) |
| 黄独无苗山雪盛 | 黄精无苗山雪盛 | 1 | [杜甫 · 乾元中寓居同谷县作歌七首 二](https://www.guwendao.net/mingju/juv_350f4b82b697.aspx) |
| 惟梦闲人不梦君 | 唯梦闲人不梦君 | 1 | [元稹 · 酬乐天频梦微之](https://zh.wikisource.org/zh-hans/%E9%85%AC%E6%A8%82%E5%A4%A9%E9%A0%BB%E5%A4%A2%E5%BE%AE%E4%B9%8B) |
| 留得残荷听雨声 | 留得枯荷听雨声 | 1 | [李商隐 · 宿骆氏亭寄怀崔雍衮](https://m.guwendao.net/mingju/juv_cfa9f148488b.aspx) |
| 山雪河冰野萧瑟 | 缺 / Missing | 1 | [杜甫 · 悲青坂](https://m.guwendao.net/mingju/juv_aa7e8479c6ef.aspx) |
| 半夜钟声到客船 | 夜半钟声到客船 | 1 | [张继 · 宿枫桥（中吴纪闻卷一引）](https://zh.wikisource.org/zh-hans/中吳紀聞/卷01) |
| 可怜半夜虚前席 | 可怜夜半虚前席 | 1 | [李商隐 · 贾生（全唐诗话卷四引）](https://zh.wikisource.org/zh-hans/全唐詩話/卷四) |
| 夜来忽梦少年事 | 夜深忽梦少年事 | 1 | [白居易 · 琵琶行（说唐诗卷六引）](https://www.shidianguji.com/book/HY1025/chapter/1kobdz65v1nh6) |
| 借问同舟客 | 缺 / Missing | 1 | [孟浩然 · 宿永嘉江寄山阴崔少府国辅](https://m.gushiwen.cn/shiwenv_6380ba51b16c.aspx) |
| 沙路雪中平 | 砂路雪中平 | 1 | [刘长卿 · 酬张夏雪夜赴州访别途中苦寒作（诗人玉屑引）](https://zh.wikisource.org/zh-hans/詩人玉屑/卷03) |
| 风吹仙袂飘飘举 | 风吹仙袂飘飖举 | 1 | [白居易 · 长恨歌（长恨歌传引）](https://www.gushiwen.cn/guwen/bookv_9e40eaca1802.aspx) |
| 随君直到夜郎西 | 随风直到夜郎西 | 1 | [李白 · 闻王昌龄左迁龙标遥有此寄](https://www.guwendao.net/mingju/juv_a43d24de7205.aspx) |
| 肠断江春欲尽头 | 肠断春江欲尽头 | 1 | [杜甫 · 绝句漫兴九首 其五](https://m.gushiwen.cn/shiwenv_302281bfb505.aspx) |
| 环珮空归月夜魂 | 环佩空归月夜魂 | 1 | [杜甫 · 咏怀古迹五首 其三（珮同佩）](https://www.gushiwen.cn/mingju/juv_0df1b0ba7ea9.aspx) |
| 三湘愁鬓逢秋色 | 三湘衰鬓逢秋色 | 1 | [卢纶 · 晚次鄂州](https://dodobook.com/index.php?id=books%2Ftangshisanbaishou%2F087) |
