#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 期国际新闻采集（RSS 通道，经本地代理）
输出：data/_raw_1214.json
"""
import json, re, os, ssl, urllib.request, urllib.error
from datetime import datetime, timezone, timedelta
import xml.etree.ElementTree as ET

PROXY = 'http://127.0.0.1:7890'
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
BASE = '/Users/xiaoxiao/WorkBuddy/2026-07-29-17-06-50'

FEEDS = [
    ('路透社', 'world', 'https://news.google.com/rss/search?q=site:reuters.com+when:3d&hl=en-US&gl=US&ceid=US:en'),
    ('BBC', 'world', 'https://feeds.bbci.co.uk/news/world/rss.xml'),
    ('BBC', 'business', 'https://feeds.bbci.co.uk/news/business/rss.xml'),
    ('BBC', 'technology', 'https://feeds.bbci.co.uk/news/technology/rss.xml'),
    ('南华早报', 'china', 'https://www.scmp.com/rss/4/feed'),
    ('南华早报', 'china-news', 'https://www.scmp.com/rss/91/feed'),
    ('南华早报', 'business', 'https://www.scmp.com/rss/92/feed'),
    ('纽约时报', 'politics', 'https://rss.nytimes.com/services/xml/rss/nyt/Politics.xml'),
    ('纽约时报', 'asia', 'https://rss.nytimes.com/services/xml/rss/nyt/AsiaPacific.xml'),
    ('纽约时报', 'business', 'https://rss.nytimes.com/services/xml/rss/nyt/Business.xml'),
    ('纽约时报', 'technology', 'https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml'),
    ('金融时报', 'home', 'https://www.ft.com/rss/home'),
    ('金融时报', 'world', 'https://www.ft.com/world?format=rss'),
    ('卫报', 'world', 'https://www.theguardian.com/world/rss'),
    ('卫报', 'us', 'https://www.theguardian.com/us-news/rss'),
    ('半岛电视台', 'all', 'https://www.aljazeera.com/xml/rss/all.xml'),
    ('Politico', 'politics', 'https://rss.politico.com/politics-news.xml'),
    ('华尔街日报', 'world', 'https://feeds.a.dj.com/rss/RSSWorldNews.xml'),
    ('CNN', 'world', 'http://rss.cnn.com/rss/edition_world.rss'),
    ('彭博社', 'politics', 'https://feeds.bloomberg.com/politics/news.rss'),
    ('彭博社', 'technology', 'https://feeds.bloomberg.com/technology/news.rss'),
    ('彭博社', 'economics', 'https://feeds.bloomberg.com/economics/news.rss'),
    ('美联社', 'ap-top', 'https://apnews.com/hub/ap-top-news?output=rss'),
]

CUTOFF = datetime(2026, 12, 13, 0, 0, tzinfo=timezone.utc)

def fetch(url, timeout=25):
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({'http': PROXY, 'https': PROXY})
    )
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/rss+xml, application/xml, text/xml, */*'})
    with opener.open(req, timeout=timeout) as r:
        return r.read()

def clean(t):
    if not t: return ''
    t = re.sub(r'<[^>]+>', ' ', t)
    t = (t.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
          .replace('&quot;', '"').replace('&#39;', "'").replace('&nbsp;', ' '))
    return re.sub(r'\s+', ' ', t).strip()

def parse_date(s):
    if not s: return None
    s = s.strip()
    fmts = ['%a, %d %b %Y %H:%M:%S %z', '%a, %d %b %Y %H:%M:%S GMT',
            '%Y-%m-%dT%H:%M:%S%z', '%Y-%m-%dT%H:%M:%SZ', '%Y-%m-%d %H:%M:%S']
    for f in fmts:
        try:
            d = datetime.strptime(s.replace('GMT', '+0000'), f)
            if d.tzinfo is None:
                d = d.replace(tzinfo=timezone.utc)
            return d
        except Exception:
            continue
    try:
        return datetime.fromisoformat(s.replace('Z', '+00:00'))
    except Exception:
        return None

out = []
errs = []
for src, tag, url in FEEDS:
    try:
        raw = fetch(url)
        root = ET.fromstring(raw)
    except Exception as e:
        errs.append(f'{src}/{tag}: {type(e).__name__}')
        continue
    items = root.findall('.//item') or root.findall('.//{http://www.w3.org/2005/Atom}entry')
    n = 0
    for it in items:
        def g(tag_names):
            for tn in tag_names:
                el = it.find(tn)
                if el is not None and (el.text or '').strip():
                    return el.text.strip()
                el = it.find('{http://www.w3.org/2005/Atom}' + tn)
                if el is not None and (el.text or '').strip():
                    return el.text.strip()
            return ''
        title = clean(g(['title']))
        link = g(['link'])
        if not link:
            le = it.find('{http://www.w3.org/2005/Atom}link')
            if le is not None:
                link = le.get('href', '')
        desc = clean(g(['description', 'summary', 'content']))
        pdate = g(['pubDate', 'published', 'updated', 'dc:date'])
        d = parse_date(pdate)
        out.append({
            'src': src, 'feed': tag, 'title': title, 'url': link,
            'desc': desc[:700], 'pub_raw': pdate,
            'pub': d.astimezone(timezone(timedelta(hours=8))).strftime('%Y-%m-%d %H:%M') if d else '',
            '_dt': d.timestamp() if d else 0,
        })
        n += 1

# 过滤：先保留近 4 天，人工再筛
recent = [a for a in out if a['_dt'] >= CUTOFF.timestamp()]
recent.sort(key=lambda x: -x['_dt'])
# 按 url 去重
seen, uniq = set(), []
for a in recent:
    k = a['url'].split('?')[0]
    if k in seen: continue
    seen.add(k); uniq.append(a)

os.makedirs(f'{BASE}/data', exist_ok=True)
json.dump({'errs': errs, 'total_raw': len(out), 'items': uniq},
          open(f'{BASE}/data/_raw_1214.json', 'w'), ensure_ascii=False, indent=1)

print('errors:', errs)
print('raw:', len(out), 'recent(>=12-13):', len(uniq))
from collections import Counter
print(Counter(a['src'] for a in uniq))
print('date range:', uniq[-1]['pub'] if uniq else '-', '->', uniq[0]['pub'] if uniq else '-')
