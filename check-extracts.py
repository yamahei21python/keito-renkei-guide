#!/usr/bin/env python3
"""抜き書き（extracts.json）の裏取りチェック。

各ガイドの extracts.json に記録された引用が、記載された行番号の位置で
原文ファイル（sources/）に実際に存在するかを全件検証する。
1件でも外れていれば終了コード 1 で落ちる。build-site.py が生成前に
これを実行するので、裏取りが通らない状態では公開物は作れない。

使い方: python3 check-extracts.py [--root <dir>] [--only <folder> ...]
"""
import json, re, sys
from pathlib import Path

FOLDERS = ['setsuzoku-kento-battery', 'kouji-futankin',
           'setsuzoku-keitai', 'gijutsu-yoken']

def norm(s):
    return re.sub(r'\s+', '', s)

def main():
    args = sys.argv[1:]
    root = Path(__file__).parent
    only = FOLDERS
    if '--root' in args:
        root = Path(args[args.index('--root') + 1])
    if '--only' in args:
        i = args.index('--only')
        only = [a for a in args[i + 1:] if not a.startswith('--')]

    failures = []
    total = 0
    cache = {}
    for d in only:
        ex = json.loads((root / d / 'extracts.json').read_text())
        for c in ex['claims']:
            for q in c.get('quotes', []):
                total += 1
                f = q['file']
                if f not in cache:
                    hits = list((root / d / 'sources').rglob(f))
                    cache[f] = (hits[0].read_text(encoding='utf-8', errors='replace').splitlines()
                                if hits else None)
                lines = cache[f]
                if lines is None:
                    failures.append(f"{d}: 原文ファイルなし {f}")
                    continue
                seg = q['text'].split('…')[0]
                qt = norm(seg) if len(norm(seg)) >= 8 else norm(q['text'])
                win = norm('\n'.join(lines[max(0, q['line'] - 2): q['line'] + 6]))
                if qt not in win:
                    failures.append(f"{d}: {f}:{q['line']} 「{q['text'][:40]}…」")
    if failures:
        print(f'裏取りチェック失敗: {len(failures)}/{total} 件が原文の記載位置にありません')
        for x in failures:
            print('  ', x)
        return 1
    print(f'裏取りチェック合格: {total} 件すべて原文の記載位置にあります')
    return 0

if __name__ == '__main__':
    sys.exit(main())
