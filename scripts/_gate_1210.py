#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, re
from collections import Counter

BASE = '/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50/'
P = BASE + 'data/diplomatic-affairs.json'
d = json.load(open(P, encoding='utf-8'))
mods = d['modules']
blocks = []
for mk, mv in mods.items():
    for it in mv['items']:
        blocks.append((mk, it))
total = len(blocks)
pc = {mk: len(mv['items']) for mk, mv in mods.items()}
print('条目总数: %d (人事%d+领事%d+访华%d+中美%d)' % (
    total, pc['personnel'], pc['consuls'], pc['visits'], pc['us_china']))

cnt = sum(len(mv['items']) for mv in mods.values())
print('[门禁1] 模块计数和=%d vs 条目=%d: %s' % (cnt, total, 'PASS' if cnt == total else 'FAIL'))

h = open(BASE + 'diplomatic-affairs.html', encoding='utf-8').read()
badges = re.findall(r'ev-badge (upcoming|ongoing|completed)"', h)
bc = Counter(badges)
print('[门禁2] 徽标: upcoming=%d ongoing=%d completed=%d 合计=%d vs %d: %s' % (
    bc['upcoming'], bc['ongoing'], bc['completed'], len(badges), total,
    'PASS' if len(badges) == total else 'FAIL'))
evh = h.count('class="ev-header"')
print('         ev-header=%d: %s' % (evh, 'PASS' if evh == total else 'FAIL'))

ph = open(P, encoding='utf-8').read()
real_ph = ['待核实', '待完善', 'XXX', 'TODO', 'TBD', '待回填', '此处']
phits = [(w, ph.count(w)) for w in real_ph if ph.count(w) > 0]
print('[门禁3] 真实占位词命中=%s: %s' % (phits if phits else '无', 'PASS' if not phits else 'FAIL'))

print('[门禁4] markdown ** 计数=%d: %s' % (ph.count('**'), 'PASS' if ph.count('**') == 0 else 'FAIL'))

bl = ['toutiao', '163.com', 'sohu', 'so.html5.qq.com', 'hongkongdaily', 'gzylhyzx', 'laserfair']
blhits = []
for dom in bl:
    n = ph.count(dom) + h.count(dom)
    if n:
        blhits.append((dom, n))
print('[门禁5] 黑名单域命中=%s: %s' % (blhits if blhits else '无', 'PASS' if not blhits else 'FAIL'))

disc = h.count('class="disclaimer"')
print('[门禁6] disclaimer=%d: %s' % (disc, 'PASS' if disc >= 1 else 'FAIL'))

h2 = open(BASE + 'gh-pages/diplomatic-affairs.html', encoding='utf-8').read()
rn, gn = h.count('IRA-NAV-V5'), h2.count('IRA-NAV-V5')
print('[门禁7] IRA-NAV: 根目录=%d gh-pages=%d: %s' % (rn, gn, 'PASS' if rn >= 1 and gn >= 1 else 'FAIL'))

print('[附加] &amp;nbsp; JSON=%d HTML=%d' % (ph.count('&amp;nbsp;'), h.count('&amp;nbsp;')))
print('[附加] >None< 出现=%d' % (h.count('>None<')))
ids = [it.get('id') for _, it in blocks]
dup = [k for k, v in Counter(ids).items() if v > 1]
print('[附加] 重复ID=%s' % (dup if dup else '无'))
titles = [it.get('headline') for _, it in blocks if it.get('headline')]
dupt = [k for k, v in Counter(titles).items() if v > 1]
print('[附加] 重复非空标题数=%d' % len(dupt))
dang = sum(1 for mk, it in blocks if mk == 'visits' and '· </span>' in it.get('headline', ''))
print('[附加] 悬空position=%d' % dang)
# 逐条核对新增/回填条目存在
for tid in ['evt-visit-072', 'evt-visit-073', 'evt-visit-074', 'evt-visit-075', 'evt-visit-076', 'evt-uscn-002']:
    mk, it = None, None
    for m, mv in mods.items():
        for x in mv['items']:
            if x.get('id') == tid:
                mk, it = m, x
                break
    if it:
        print('  %s: phase=%s desc_len=%d' % (tid, it.get('phase'), len(it.get('description', ''))))
    else:
        print('  %s: 缺失!!' % tid)
