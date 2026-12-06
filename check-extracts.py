#!/usr/bin/env python3
"""抜き書き（extracts.json）の裏取りチェック（ゲート）。

照合ルールの正準は imozuru の report.py --check（引用が原文の指定行に
そのまま在るかを、行番号の数え方・空白のそろえ方まで含めて判定する）。
ここでは独自ルールを持たず、4フォルダ分をまとめて実行して合否を返すだけ。
1フォルダでも落ちれば終了コード 1。build-site.py が生成前に実行するので、
裏取りが通らない状態では公開物は作れない。

使い方: python3 check-extracts.py
"""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).parent
_CANDIDATES = [Path.home() / 'workspace/custom-skills/imozuru/scripts/report.py',
               Path.home() / '.config/opencode/skills/imozuru/scripts/report.py',
               Path.home() / 'workspace/custom-skills/imozuru/scripts/report.py']
REPORT = next((p for p in _CANDIDATES if p.exists()), _CANDIDATES[0])
FOLDERS = ['setsuzoku-kento-battery', 'kouji-futankin',
           'setsuzoku-keitai', 'gijutsu-yoken']

def main():
    failed = []
    for d in FOLDERS:
        r = subprocess.run([sys.executable, str(REPORT), str(ROOT / d), '--check'],
                           capture_output=True, text=True)
        if r.returncode != 0:
            failed.append(d)
            print(f'--- {d}: 裏取り失敗')
            print((r.stdout + r.stderr).strip())
    if failed:
        print(f'裏取りチェック失敗: {", ".join(failed)}')
        return 1
    print('裏取りチェック合格: 4フォルダすべて report.py --check 通過')
    return 0

if __name__ == '__main__':
    sys.exit(main())
