import re, sys, html as H
def conv(md, title):
    out=[]; lines=md.split('\n'); i=0; intable=False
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
        elif ln.startswith('## '):
            t=ln[3:]
            out.append(f'<h2>{H.escape(t)}</h2>')
        elif ln.startswith('- '):
            items=[]
            items.append(ln[2:])
            while i < len(lines) and lines[i].startswith('- '): items.append(lines[i][2:]); i+=1
            out.append('<ul>'+''.join(f'<li>{inline(x)}</li>' for x in items)+'</ul>')
        elif ln.strip():
            out.append(f'<p>{inline(ln)}</p>')
    return '\n'.join(out)
def inline(s):
    s=H.escape(s)
    s=re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s=re.sub(r'`(.+?)`', r'<code>\1</code>', s)
    return s
css=open('/home/hatch/research/keito-renkei/guide.css').read()
for src, dst, title in [
  ('/home/hatch/research/keito-renkei/setsuzoku-keitai/keitai-guide.md','/home/hatch/research/keito-renkei/setsuzoku-keitai/keitai-guide.html','接続形態と空容量の読み方（系統用蓄電池向け）'),
  ('/home/hatch/research/keito-renkei/gijutsu-yoken/yoken-guide.md','/home/hatch/research/keito-renkei/gijutsu-yoken/yoken-guide.html','技術要件の具体値（系統用蓄電池向け）')]:
    body=conv(open(src).read(), title)
    # 既存ガイドと同じ構造に整える: .wrap で囲み、h2 ごとに <section>（白カード）化する
    parts=re.split(r'(?=<h2>)', body)
    body=(parts[0] + ''.join(f'<section>\n{p}</section>\n' for p in parts[1:]))
    body=f'<div class="wrap">\n{body}</div>'
    doc=f'<!doctype html>\n<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{title}</title>\n<style>\n{css}\n</style></head><body>\n{body}\n</body></html>\n'
    open(dst,'w').write(doc)
    print(dst, len(doc.encode()))
