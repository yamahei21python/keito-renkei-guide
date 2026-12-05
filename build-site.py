#!/usr/bin/env python3
"""作業場のガイドから公開用ツリー site/ を生成する。
- CSSは guide.css を <link> 参照に置き換える
- 表紙のリンクは相対パス（setsuzoku/ / futankin/）に直す
使い方: python3 build-site.py
"""
import re, shutil
from pathlib import Path

ROOT = Path(__file__).parent
SITE = ROOT / 'site'

def swap_style(html: str, css_href: str) -> str:
    return re.sub(r'<style>.*?</style>', f'<link rel="stylesheet" href="{css_href}">', html, flags=re.S)

SITE.mkdir(exist_ok=True)
shutil.copy(ROOT / 'guide.css', SITE / 'guide.css')

# 表紙
cover = (ROOT / 'index.html').read_text()
cover = swap_style(cover, 'guide.css')
cover = cover.replace('sandbox://research/keito-renkei/setsuzoku-kento-battery/guide.html', 'setsuzoku/')
cover = cover.replace('sandbox://research/keito-renkei/kouji-futankin/futankin-guide.html', 'futankin/')
(SITE / 'index.html').write_text(cover)

# 申込書ガイド
g1 = (ROOT / 'setsuzoku-kento-battery' / 'guide.html').read_text()
g1 = swap_style(g1, '../guide.css')
(SITE / 'setsuzoku').mkdir(exist_ok=True)
(SITE / 'setsuzoku' / 'index.html').write_text(g1)

# 負担金ガイド
g2 = (ROOT / 'kouji-futankin' / 'futankin-guide.html').read_text()
g2 = swap_style(g2, '../guide.css')
(SITE / 'futankin').mkdir(exist_ok=True)
(SITE / 'futankin' / 'index.html').write_text(g2)

print('site/ を生成しました')
