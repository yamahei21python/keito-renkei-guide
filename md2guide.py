#!/usr/bin/env python3
"""Markdownのガイド原稿 → body.html フラグメント変換（このフォルダ専用）。
全文HTMLは作らない。組み立ては build-site.py が一元的に行う。
フラグメントは .wrap の中身（h1〜、h2ごとに <section> 化）だけを返す。

原稿の約束事（追加分）:
- ### は h3、数字リスト（1. 〜）は ol、「- [ ] 」で始まるリストは <ul class="check">
- > で始まる行のまとまりは callout（先頭行が「> blue」だけなら class="callout blue"）
- <!-- raw --> 〜 <!-- /raw --> の間はHTMLをそのまま通す（header・nav・footer等）
- ## の直前の <!-- id:xxx --> は、その節の <section id="xxx"> になる
- 表の見出しセル末尾の {26%} は <th style="width:26%"> になる
- セル・本文中の <br> と <span class="src">・<span class="tag a〜d"> はHTMLとして通す
"""
import re, html as H
from pathlib import Path

RESTORE = [
    (r'&lt;br&gt;', '<br>'),
    (r'&lt;span class=&quot;(tag [abcd]|src)&quot;&gt;', r'<span class="\1">'),
    (r'&lt;/span&gt;', '</span>'),
]

def inline(s):
    s = H.escape(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'`(.+?)`', r'<code>\1</code>', s)
    for pat, rep in RESTORE:
        s = re.sub(pat, rep, s)
    return s

def conv(md):
    out = []  # (kind, html) kind: block / h2 / raw
    lines = md.split('\n'); i = 0
    pending_id = None
    while i < len(lines):
        ln = lines[i]
        if ln.strip() == '<!-- raw -->':
            buf = []
            i += 1
            while i < len(lines) and lines[i].strip() != '<!-- /raw -->':
                buf.append(lines[i]); i += 1
            i += 1
            out.append(('raw', '\n'.join(buf))); continue
        m = re.match(r'<!-- id:([\w-]+) -->$', ln.strip())
        if m:
            pending_id = m.group(1); i += 1; continue
        if ln.strip() == '<!-- /section -->':
            out.append(('close', '')); i += 1; continue
        if ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(set(c) <= set('-: ') for c in cells): rows.append(cells)
                i += 1
            def th(c):
                mm = re.match(r'^(.*) \{(\d+%)\}$', c)
                if mm: return f'<th style="width:{mm.group(2)}">{inline(mm.group(1))}</th>'
                return f'<th>{inline(c)}</th>'
            t = '<table><tr>' + ''.join(th(c) for c in rows[0]) + '</tr>'
            for r in rows[1:]:
                t += '<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>'
            out.append(('block', t + '</table>')); continue
        if ln.startswith('> ') or ln.strip() == '>':
            buf = []
            while i < len(lines) and (lines[i].startswith('> ') or lines[i].strip() == '>'):
                buf.append(lines[i][2:] if lines[i].startswith('> ') else ''); i += 1
            cls = 'callout'
            if buf and buf[0].strip() == 'blue':
                cls = 'callout blue'; buf = buf[1:]
            inner = '<br>\n'.join(inline(x) if x else '' for x in buf).replace('<br>\n<br>', '<br>')
            out.append(('block', f'<div class="{cls}">' + '\n'.join(inline(x) for x in buf) + '</div>')); continue
        i += 1
        if ln.startswith('# '): out.append(('block', f'<h1>{H.escape(ln[2:])}</h1>'))
        elif ln.startswith('## '):
            tag = f'<section id="{pending_id}">' if pending_id else '<section>'
            out.append(('h2', (tag, f'<h2>{H.escape(ln[3:])}</h2>'))); pending_id = None
        elif ln.startswith('### '): out.append(('block', f'<h3>{H.escape(ln[4:])}</h3>'))
        elif ln.startswith('- '):
            items = [ln[2:]]
            while i < len(lines) and lines[i].startswith('- '): items.append(lines[i][2:]); i += 1
            if all(x.startswith('[ ] ') for x in items):
                out.append(('block', '<ul class="check">' + ''.join(f'<li>{inline(x[4:])}</li>' for x in items) + '</ul>'))
            else:
                out.append(('block', '<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + '</ul>'))
        elif re.match(r'\d+\. ', ln):
            items = [re.sub(r'^\d+\. ', '', ln)]
            while i < len(lines) and re.match(r'\d+\. ', lines[i]): items.append(re.sub(r'^\d+\. ', '', lines[i])); i += 1
            out.append(('block', '<ol>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + '</ol>'))
        elif ln.strip(): out.append(('block', f'<p>{inline(ln)}</p>'))
    # section 組み立て: h2 のたびに前の section を閉じる
    res = []; open_sec = False
    for kind, val in out:
        if kind == 'h2':
            if open_sec: res.append('</section>')
            res.append(val[0]); res.append(val[1]); open_sec = True
        elif kind == 'close':
            if open_sec: res.append('</section>'); open_sec = False
        else:
            res.append(val)
    if open_sec: res[-1] += '</section>'
    return '\n'.join(res) + '\n'

ROOT = Path(__file__).parent
PAIRS = [('setsuzoku-keitai/keitai-guide.md', 'setsuzoku-keitai/body.html'),
         ('gijutsu-yoken/yoken-guide.md', 'gijutsu-yoken/body.html'),
         ('setsuzoku-kento-battery/setsuzoku-guide.md', 'setsuzoku-kento-battery/body.html'),
         ('kouji-futankin/futankin-guide.md', 'kouji-futankin/body.html')]
if __name__ == '__main__':
    for src, dst in PAIRS:
        if (ROOT / src).exists():
            (ROOT / dst).write_text(conv((ROOT / src).read_text()))
            print('fragment:', dst)
