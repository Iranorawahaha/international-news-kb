#!/usr/bin/env python3
"""2026-12-04 数据修正：4 处 URL 缺陷（3 处 slug 截断 + 1 处 404 缺 slug）。
全部经官方源核验：
  - SCMP 3376760 / 3376714 → 官方 RSS item 级命中
  - NYT live → 官方 Politics/Business RSS item 级命中
  - federalregister 2026-24549 → Federal Register API html_url 字段
"""
import json
import shutil
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ND = os.path.join(BASE, "data", "news-data.json")

PATCH = {
    "https://www.federalregister.gov/documents/2026/12/03/2026-24549":
        "https://www.federalregister.gov/documents/2026/12/03/2026-24549/notice-of-determination-and-request-for-comments-concerning-proposed-action-in-the-section-301",
    "https://www.scmp.com/news/china/military/article/3376760/chinese-military-unveils-life-size-humanoid-combat-support-robo":
        "https://www.scmp.com/news/china/military/article/3376760/chinese-military-unveils-life-size-humanoid-combat-support-robot",
    "https://www.scmp.com/news/china/diplomacy/article/3376714/china-declares-scarborough-shoal-reefs-healthy-and-vigorous-af":
        "https://www.scmp.com/news/china/diplomacy/article/3376714/china-declares-scarborough-shoal-reefs-healthy-and-vigorous-after-marine-survey",
    "https://www.nytimes.com/live/2026/12/03/business/jensen-huang-nvidia-congress/nvidias-general-counsel-suggests-chinese-m":
        "https://www.nytimes.com/live/2026/12/03/business/jensen-huang-nvidia-congress/nvidias-general-counsel-suggests-chinese-military-companies-helped-shape-us-chip-rules-lawmakers-say",
}

def main():
    shutil.copy(ND, ND + ".bak-20261204-pre")
    with open(ND) as f:
        d = json.load(f)

    hits = {k: 0 for k in PATCH}
    for group in d["archive"].values():
        for a in group:
            u = (a.get("url") or "").strip()
            if u in PATCH:
                a["url"] = PATCH[u]
                hits[u] += 1

    for k, v in hits.items():
        assert v == 1, f"URL 命中次数异常 {v}: {k}"
    print("✅ 4 处 URL 修正完成")

    with open(ND, "w") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)

    # 回读校验
    with open(ND) as f:
        d2 = json.load(f)
    urls = {a.get("url") for g in d2["archive"].values() for a in g}
    for v in PATCH.values():
        assert v in urls, f"回读失败: {v}"
    print("✅ 回读校验通过")


if __name__ == "__main__":
    main()
