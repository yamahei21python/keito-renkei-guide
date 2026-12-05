#!/usr/bin/env python3
"""Markdownのガイド原稿 → body.html フラグメント変換（このフォルダ専用）。
全文HTMLは作らない。組み立ては build-site.py が一元的に行う。
フラグメントは .wrap の中身（h1〜、h2ごとに <section> 化）だけを返す。"""
import re, html as H
from pathlib import Path

def inline(s):
    s=H.escape(s)
    s=re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s=re.sub(r'`(.+?)`', r'<code>\1</code>', s)
    return s

def conv(md):
    out=[]; lines=md.split('\n'); i=0
    while i < len(lines):
        ln=lines[i]
        if ln.startswith('|'):
            rows=[]
            while i < len(lines) and lines[i].startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(set(c)<=set('-: ') for c in cells): rows.append(cells)
                i+=1
            t='<table><tr>'+''.join(f'<th>{H.escape(c)}</th>' for c in rows[0])+'</tr>'
            for r in rows[1:]: t+='<tr>'+''.join(f'<td>{H.escape(c)}</td>' for c in r)+'</tr>'
            out.append(t+'</table>'); continue
        i+=1
        if ln.startswith('# '): out.append(f'<h1>{H.escape(ln[2:])}</h1>')
        elif ln.startswith('## '): out.append(f'<h2>{H.escape(ln[3:])}</h2>')
        elif ln.startswith('- '):
            items=[ln[2:]]
            while i < len(lines) and lines[i].startswith('- '): items.append(lines[i][2:]); i+=1
            out.append('<ul>'+''.join(f'<li>{inline(x)}</li>' for x in items)+'</ul>')
        elif ln.strip(): out.append(f'<p>{inline(ln)}</p>')
    body='\n'.join(out)
    parts=re.split(r'(?=<h2>)', body)
    return parts[0] + ''.join(f'<section>\n{p}</section>\n' for p in parts[1:])

ROOT=Path(__file__).parent
for src, dst in [('setsuzoku-keitai/keitai-guide.md','setsuzoku-keitai/body.html'),
                 ('gijutsu-yoken/yoken-guide.md','gijutsu-yoken/body.html')]:
    (ROOT/dst).write_text(conv((ROOT/src).read_text()))
    print('fragment:', dst)
