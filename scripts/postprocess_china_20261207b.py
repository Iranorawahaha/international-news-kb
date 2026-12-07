# -*- coding: utf-8 -*-
import json, re
PATH = '/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50/data/china-news.json'
TODAY = '2026-12-07'
d = json.load(open(PATH, encoding='utf-8'))
t = d['archive'][TODAY]

# 1) 删联合早报版孟庆丰（与央视官方通报同事件）
t = [a for a in t if not a['title'].startswith('中国公安部原副部长孟庆丰')]

for a in t:
    # 2) 东北全面振兴：重写摘要
    if '东北全面振兴十年' in a['title']:
        a['title'] = '东北全面振兴十年 东北地区累计进出口11.93万亿元'
        a['priority_score'] = 80
        a['summary'] = ('沈阳海关数据显示，东北全面振兴建设十年来，东北地区累计进出口11.93万亿元，'
                        '进出口值由2016年超8000亿元增至2025年超1.2万亿元。今年前10个月东北地区进出口总值1.1万亿元，'
                        '比去年提前近一个月突破万亿元，月度进出口值连续8个月超1000亿元，对共建"一带一路"国家贸易占比超六成。'
                        '十年来贸易伙伴由217个增至235个，民营企业进出口占比由30.7%提升至46.8%，已成为东北第一大外贸主体；'
                        '装备制造业引领作用突出，集成电路出口年均增速达46.3%，大宗商品进口实现翻番、占地区进口总值超五成。')
    # 3) 天问二号 归部委动态最高分
    if '天问二号' in a['title']:
        a['priority_score'] = 95

# 4) 排序：部委动态按分数降序，元首/高层/会议/政策/部委/经贸/人事
order = {'元首动态': 0, '高层动态': 1, '重要会议': 2, '政策发布': 3,
         '部委动态': 4, '经贸动向': 5, '人事任免': 6}
t.sort(key=lambda x: order.get(x['category'], 9))       # 稳定排序，保持分数降序

d['archive'][TODAY] = t
all_arts = []
for k in d['archive']:
    all_arts.extend(d['archive'][k])
d['todayCount'] = len(t)
d['stats']['totalArticles'] = len(all_arts)
d['stats']['summitCount'] = len([x for x in all_arts if x.get('is_summit_level')])
json.dump(d, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

from collections import Counter
print('最终 %d 条' % len(t))
for i, a in enumerate(t, 1):
    print('%2d [%s|%s|%s|%s] %s' % (i, a['category'], a['priority_score'], a['date'], a['source'], a['title']))
print(Counter(a['category'] for a in t))
hi = len([x for x in t if x['priority_score'] >= 85])
print('100分 %d | >=85 %d (%.0f%%) | 最短摘要 %d' % (
    len([x for x in t if x['priority_score'] == 100]), hi, hi * 100.0 / len(t),
    min(len(x['summary']) for x in t)))
