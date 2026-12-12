# -*- coding: utf-8 -*-
"""国内看板 2026-12-13 质量后处理：45 -> 精简保留 + 补录窗口内实质新闻。"""
import json, html, shutil, sys
from datetime import datetime

JSON = '/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50/data/china-news.json'
d = json.load(open(JSON, encoding='utf-8'))
TODAY = d['today']  # 2026-12-13
items = d['archive'][TODAY]

# 幂等守卫：已处理（今日条数已收敛且含补录标题）则中止
titles = [i['title'] for i in items]
if len(items) <= 12 and any('家庭教育发展' in t for t in titles):
    print('ALREADY_PROCESSED -> skip'); sys.exit(0)

shutil.copy(JSON, JSON + '.bak-20261213-pre2')
NOW = '2026-12-13 ' + datetime.now().strftime('%H:%M:%S')

def find(kw):
    hits = [i for i in items if kw in i['title']]
    return hits[0] if hits else None

kept = []

# 1) G20 出访述评潮 8 条 -> 合并为 1 条元首预告综合主稿
g = find('国际社会期待习近平主席出席二十国集团')
if g:
    g['title'] = '习近平将于12月13日至16日赴美国出席二十国集团领导人第二十一次峰会'
    g['summary'] = ('应美利坚合众国总统特朗普邀请，国家主席习近平将于12月13日至16日赴美国迈阿密出席'
                    '二十国集团领导人第二十一次峰会并发表重要讲话，围绕“促进经济增长和繁荣”主题阐述中方立场主张。'
                    '多国人士表示，期待习近平主席在本次峰会上阐述推进开放合作、完善全球经济治理的中国主张，'
                    '为世界经济增长和全球发展繁荣注入新动力。')
    g['category'] = '元首动态'; g['priority_score'] = 100
    g['is_summit_level'] = True; g['source'] = '中国政府网·要闻'
    kept.append(g)

# 2) 卢小青被查：zaobao 空摘要 -> 官方源（央视）
l = find('卢小青')
if l:
    l['title'] = '江西省委原常委、宣传部原部长卢小青接受审查调查'
    l['url'] = 'https://news.cctv.com/2026/12/12/ARTIhC7BWzeE5HfUp0Bt1c9f261212.shtml'
    l['source'] = '央视新闻'; l['category'] = '人事任免'; l['priority_score'] = 87
    l['summary'] = ('据中央纪委国家监委网站通报，江西省委原常委、宣传部原部长卢小青涉嫌严重违纪违法，'
                    '目前正接受中央纪委国家监委纪律审查和监察调查。卢小青于2026年5月卸任江西省委常委、宣传部部长职务。')
    kept.append(l)

# 3) 商务部约谈通用汽车：改挂 mofcom 官方源，重写实质摘要，归经贸动向
b = find('商务部新闻发言人就约谈通用汽车')
if b:
    b['url'] = ('https://www.mofcom.gov.cn/xwfb/xwfyrth/art/2026/'
                'art_3bd929dea1f341e5825d6766d155bbbc.html')
    b['source'] = '商务部'; b['category'] = '经贸动向'; b['priority_score'] = 85
    b['summary'] = ('针对美方以所谓安全风险为由加快推动《2026年网联汽车安全法案》、拟限制中国网联汽车及相关软硬件'
                    '在美进口生产和销售，商务部近日约谈通用汽车等美国车企，了解法案具体情况，提醒有关企业不要做'
                    '有损中美经贸关系稳定的事。中方敦促美方停止泛化国家安全概念、停止将经贸问题政治化武器化，'
                    '将密切关注事态发展，必要时采取措施坚决维护中国企业正当合法权益。')
    kept.append(b)

# 4) 发改委扩大内需明年部署（合并 [36] 同源稿）
f = find('国家发展改革委部署深入实施扩大内需战略')
if f:
    f['category'] = '经贸动向'; f['priority_score'] = 85
    f['summary'] = ('记者从全国发展和改革工作会议上获悉，明年国家发展改革委将深入实施扩大内需战略，'
                    '整体优化扩大内需政策，实施好积极有为的宏观政策，重点围绕扩内需稳就业、促改革惠民生推出多项举措，'
                    '加快培育和激发内需潜力，扎实推进“两重”建设，高质量实施“两新”政策，'
                    '深化重点领域改革，加快构建全国统一大市场，加大稳就业力度。')
    kept.append(f)

def add(title, url, source, cat, score, summary, date='2026-12-12'):
    return {'title': title, 'url': url, 'date': date, 'source': source,
            'category': cat, 'priority_score': score, 'is_summit_level': False,
            'summary': summary, 'collectedAt': NOW}

# 补录 1：家庭教育"十五五"规划（联播快讯漏采）
kept.append(add(
    '18部门联合印发《家庭教育发展“十五五”规划》',
    'https://ysxw.cctv.cn/article.html?toc_style_id=feeds_default&item_id=11058637740837887741&channelId=1215',
    '央视新闻', '政策发布', 80,
    '全国妇联、中央宣传部、中央政法委等18部门12月12日联合印发《家庭教育发展“十五五”规划》，'
    '部署品德教育筑基、阵地联动赋能、专业化队伍培育、指导服务提质4项行动和8个计划。规划提出，到2030年'
    '覆盖城乡的家庭教育指导服务体系更加完善，城市社区和农村社区家长学校或家庭教育指导服务站点覆盖率'
    '分别达95%和85%，积极稳妥推进人工智能赋能家庭教育。'))

# 补录 2：全国医保工作会议（联播医保惠民稿深化）
kept.append(add(
    '2026年全国医疗保障工作会议召开 医保药品目录新增107个品种',
    'https://news.cctv.com/2026/12/12/ARTI8WZIz6v7EzWcoOIuwSqZ261212.shtml',
    '央视新闻', '部委动态', 85,
    '2026年全国医疗保障工作会议12月12日召开。2026年全国基本医保参保13.31亿人，连续两年增长；'
    '国家医保药品目录新增107个品种，其中一类新药51个创历史新高，覆盖肿瘤、罕见病、慢性病等领域；'
    '1至11月跨省异地就医直接结算3.4亿人次，减少群众垫付2007.58亿元。11月28日医保钱包2.0上线，'
    '截至12月10日个人账户共济超434万人次、资金30.96亿元。2027年居民医保个人缴费标准连续3年保持400元。'))

# 补录 3：京津冀外贸破5万亿（联播快讯漏采，经贸里程碑）
kept.append(add(
    '前11个月京津冀区域外贸进出口首次突破5万亿元',
    'https://ysxw.cctv.cn/video.html?toc_style_id=video_default&t=1797076532737&item_id=14377788051567502717&channelId=1117',
    '央视新闻', '经贸动向', 85,
    '据北京海关统计，2026年前11个月京津冀区域进出口5.06万亿元，首次站上5万亿元台阶，已超去年全年外贸总值，'
    '同比增长17.8%，占全国进出口总值的10.2%；对167个国家和地区进出口实现增长，'
    '对共建“一带一路”国家进出口占区域外贸总值的53.7%。'))

d['archive'][TODAY] = kept
d['todayCount'] = len(kept)

# 全量 HTML 实体清洗（渲染修复，非内容改动）
for dt in d['archive']:
    for i in d['archive'][dt]:
        for k in ('title', 'summary'):
            if k in i and isinstance(i[k], str):
                i[k] = html.unescape(i[k])

# 更新统计字段（保留原键名）
total = sum(len(v) for v in d['archive'].values())
d['stats'] = {'totalArticles': total, 'dateCount': len(d['dates']),
              'latestDate': TODAY,
              'summitCount': sum(1 for i in kept if i.get('is_summit_level'))}

json.dump(d, open(JSON, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---- 校验 ----
print('今日条数:', len(kept))
print('日期异常(date<12-12):', [(i['title'][:18], i['date']) for i in kept if i['date'] < '2026-12-12'])
print('collectedAt异常:', [(i['title'][:18], i['collectedAt']) for i in kept if not i['collectedAt'].startswith('2026-12-13')])
urls = [i['url'] for i in kept]
print('重复URL:', len(urls) - len(set(urls)))
hist = set()
for dt in d['archive']:
    if dt == TODAY: continue
    for i in d['archive'][dt]: hist.add(i['url'])
print('跨期URL交集:', [i['title'][:18] for i in kept if i['url'] in hist])
print('裸实体:', [i['title'][:15] for i in kept if '&amp;' in (i['summary'] or '') or '&nbsp;' in (i['summary'] or '')])
print('字段缺失:', [i['title'][:15] for i in kept if not all(i.get(k) for k in ('title','url','date','source','category','summary'))])
print('分类分布:', {c: sum(1 for i in kept if i['category'] == c) for c in sorted(set(i['category'] for i in kept))})
print('分数:', sorted([i['priority_score'] for i in kept], reverse=True))
print('≥85占比: %d/%d' % (sum(1 for i in kept if i['priority_score'] >= 85), len(kept)))
print('最短摘要:', min(len(i['summary']) for i in kept))
print('全库总条数:', total, '| stats:', d['stats'])
