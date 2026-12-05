#!/usr/bin/env python3
"""系統連系ガイドの単一ビルダー。
全ページ（表紙＋ガイド4本）を、フラグメント（body.html / index-body.html）と
共通CSS（guide.css）から同じ構造で生成する。HTMLを手書きしないこと。
- 作業場版: CSSを <style> に埋め込んだ単独HTML
- 公開版 site/: CSSは <link> 参照、表紙のリンクは相対パス化
使い方: python3 build-site.py"""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).parent
SITE = ROOT / 'site'
CSS = (ROOT / 'guide.css').read_text()

subprocess.run([sys.executable, str(ROOT / 'md2guide.py')], check=True)

def page(title, fragment, css_block):
    return (f'<!doctype html>\n<html lang="ja"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{title}</title>\n{css_block}</head><body>\n'
            f'<div class="wrap">\n{fragment}</div>\n</body></html>\n')

GUIDES = [
    # (フォルダ, 単独HTML名, タイトル, 公開スラッグ)
    ('setsuzoku-kento-battery', 'guide.html', '接続検討申込書 実務ガイド（蓄電池向け）— 書き方と提出後の変更', 'setsuzoku'),
    ('kouji-futankin', 'futankin-guide.html', '工事費負担金（系統連系）まとめ', 'futankin'),
    ('setsuzoku-keitai', 'keitai-guide.html', '接続形態と空容量の読み方（系統用蓄電池向け）', 'keitai'),
    ('gijutsu-yoken', 'yoken-guide.html', '技術要件の具体値（系統用蓄電池向け）', 'yoken'),
]

SITE.mkdir(exist_ok=True)
(SITE / 'guide.css').write_text(CSS)

for folder, standalone, title, slug in GUIDES:
    frag = (ROOT / folder / 'body.html').read_text()
    (ROOT / folder / standalone).write_text(page(title, frag, f'<style>\n{CSS}\n</style>'))
    d = SITE / slug; d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(page(title, frag, '<link rel="stylesheet" href="../guide.css">'))
    print('built:', slug)

cover_frag = (ROOT / 'index-body.html').read_text()
(ROOT / 'index.html').write_text(page('系統連系 実務ガイド', cover_frag, f'<style>\n{CSS}\n</style>'))
site_cover = cover_frag
for folder, standalone, _t, slug in GUIDES:
    site_cover = site_cover.replace(f'sandbox://research/keito-renkei/{folder}/{standalone}', f'{slug}/')
(SITE / 'index.html').write_text(page('系統連系 実務ガイド', site_cover, '<link rel="stylesheet" href="guide.css">'))
print('built: cover')
