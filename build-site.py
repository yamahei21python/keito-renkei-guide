#!/usr/bin/env python3
"""系統連系ガイドの単一ビルダー。
全ページ（表紙＋ガイド4本）を、フラグメント（body.html / index-body.html）と
共通CSS（guide.css）から同じ構造で生成する。HTMLを手書きしないこと。
- 作業場版: CSSを <style> に埋め込んだ単独HTML
- 公開版 site/: CSSは <link> 参照、表紙のリンクは相対パス化
使い方: python3 build-site.py"""
import subprocess, sys, re
from pathlib import Path

ROOT = Path(__file__).parent
SITE = ROOT / 'site'
CSS = (ROOT / 'guide.css').read_text()

# 裏取りゲート: 抜き書きの引用が原文の記載位置になければ生成を止める
subprocess.run([sys.executable, str(ROOT / 'check-extracts.py')], check=True)

subprocess.run([sys.executable, str(ROOT / 'md2guide.py')], check=True)

def page(title, fragment, css_block):
    return (f'<!doctype html>\n<html lang="ja"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{title}</title>\n{css_block}</head><body>\n'
            f'<div class="wrap">\n{fragment}</div>\n</body></html>\n')

GUIDES = [
    # (フォルダ, 単独HTML名, タイトル, 公開スラッグ)
    ('setsuzoku-kento-battery', 'guide.html', '接続検討申込書 実務ガイド（系統用蓄電池向け）', 'setsuzoku'),
    ('kouji-futankin', 'futankin-guide.html', '工事費負担金（系統連系）まとめ', 'futankin'),
    ('setsuzoku-keitai', 'keitai-guide.html', '接続形態と空容量の読み方（系統用蓄電池向け）', 'keitai'),
    ('gijutsu-yoken', 'yoken-guide.html', '技術要件の具体値（系統用蓄電池向け）', 'yoken'),
]

SITE.mkdir(exist_ok=True)
(SITE / 'guide.css').write_text(CSS)

for folder, standalone, title, slug in GUIDES:
    frag = (ROOT / folder / 'body.html').read_text()
    frag = re.sub(r'<h1>.*?</h1>', f'<h1>{title}</h1>', frag, count=1)  # h1は正準タイトルで固定
    (ROOT / folder / standalone).write_text(page(title, frag, f'<style>\n{CSS}\n</style>'))
    d = SITE / slug; d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(page(title, frag, '<link rel="stylesheet" href="../guide.css">'))
    print('built:', slug)

cover_frag = (ROOT / 'index-body.html').read_text()
(ROOT / 'index.html').write_text(page('系統連系 実務ガイド', cover_frag, f'<style>\n{CSS}\n</style>'))
site_cover = cover_frag
for folder, standalone, _t, slug in GUIDES:
    site_cover = site_cover.replace(f'sandbox://research/keito-renkei/{folder}/{standalone}', f'{slug}/')
# シミュレーター（単一HTMLのまま site/simulator/ へ配置し、表紙からリンクする）
sim_src = ROOT / 'simulator' / 'index.html'
assert sim_src.exists(), 'simulator/index.html が無い。先に simulator/build.py を実行すること'
sim_dir = SITE / 'simulator'; sim_dir.mkdir(exist_ok=True)
(sim_dir / 'index.html').write_text(sim_src.read_text())
site_cover = site_cover.replace('sandbox://research/keito-renkei/simulator/index.html', 'simulator/')
print('built: simulator')
(SITE / 'index.html').write_text(page('系統連系 実務ガイド', site_cover, '<link rel="stylesheet" href="guide.css">'))
# 表紙カードのタイトルが各ガイドの正準タイトルと一致するか検証（ずれていたら落とす）
cards = dict(re.findall(r'href="([a-z]+/)"><a[^>]*>|href="([a-z]+/)"', site_cover)) if False else {}
canon_map = {g[3] + '/': g[2] for g in GUIDES}
for m in re.finditer(r'<h2><a href="([a-z]+/)">([^<]+)</a></h2>', site_cover):
    slug, card_title = m.group(1), m.group(2)
    if slug not in canon_map:
        continue  # ガイド以外のカード（シミュレーター等）は正準タイトル検証の対象外
    canon = canon_map[slug]
    assert card_title == canon, f'表紙タイトル不一致: {slug} 表紙={card_title} 正準={canon}'
print('cover titles verified')
print('built: cover')
