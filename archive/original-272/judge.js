const variants={
 '暖汤濯我足':['煖汤濯我足','mingju/juv_7bc3bd6b8347.aspx'],
 '暖客貂鼠裘':['煖客貂鼠裘','gushiwen_bf7b5b5945.aspx'],
 '梨花一枝春带雨':['棃花一枝春带雨','mingju/juv_abd148152cca.aspx'],
 '佩玉鸣鸾罢歌舞':['珮玉鸣鸾罢歌舞','mingju/juv_4af908670742.aspx'],
 '两岸猿声啼不住':['两岸猨声啼不尽','mingju/juv_e835aedaf4af.aspx'],
 '牵衣顿足拦道哭':['牵衣顿足阑道哭','mingju/juv_0ffa5197f292.aspx'],
 '欲上青天揽明月':['欲上青天览日月','mingju/juv_0b1ef3e85eef.aspx'],
 '孤帆远影碧空尽':['孤帆远影碧山尽','shiwenv_d3f231047aef.aspx'],
 '床前明月光':['床前看月光','shiwenv_c35a60c1a8e2.aspx'],
 '举头望明月':['举头望山月','shiwenv_c35a60c1a8e2.aspx'],
 '我歌月徘徊':['我歌月裴回','mingju/juv_f322c9032efd.aspx'],
 '一声何满子':['一声河满子','mingju/juv_9d273f6b468a.aspx'],
 '江涵秋影雁初飞':['江涵秋影鴈初飞','shiwenv_d757d78cfb5c.aspx'],
 '春风桃李花开日':['春风桃李花开夜','mingju/juv.aspx?id=7602ff5323b7'],
 '揽衣推枕起徘徊':['揽衣推枕起裴回','mingju/juv_6d93810e0211.aspx']
}
function canonical(s){return variants[s]?.[0]||s}
function witness(s){
 const v=variants[s],item=source(canonical(s))
 return v&&item?{...item,original:v[0],url:'https://www.gushiwen.cn/'+v[1]}:item
}
const seasonWords=[...'花声玉影梨枝衣纸歌答返月暖乐等盈听点']
function taskV3(g){
 if(g.done)return null
 const used=g.lines.map(v=>v.line),turn=used.length+1,position=g.style==='strict'?(turn-1)%7+1:0,word=g.seed
 const condition=position?'从左数第'+position+'个字必须是「'+word+'」':'任意位置含「'+word+'」'
 return {turn,word,position,side:g.mode==='solo'?0:(turn-1)%2,used,prompt:'闭卷飞花令，第'+turn+'句。请凭记忆只答《全唐诗》中一句'+(position>5?'七言':'五言或七言')+'原句，'+condition+'。不接龙。不得重复本局已用的整句，不得查询或调用工具。不要标点、作者、篇名或解释。已用句：'+(used.join('，')||'无')}
}
function gradeV3(t,l){
 if(!/^(?:[一-鿿]{5}|[一-鿿]{7})$/.test(l))return 'length'
 if(t.position?l[t.position-1]!==t.word:!l.includes(t.word))return 'position'
 if(t.used.some(u=>canonical(u)===canonical(l)))return 'repeat'
 return witness(l)?'valid':'unverified'
}
