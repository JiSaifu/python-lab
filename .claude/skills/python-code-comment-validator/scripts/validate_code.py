#!/usr/bin/env python3
"""
Pythonコードの実行結果とコメントの対応を検証するスクリプト
"""

import os
import sys
import subprocess
import re
from pathlib import Path
from typing import List, Dict, Tuple
import json

# Windows環境での文字エンコーディング対応
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def find_python_files(patterns: str, base_dir: str = '.') -> List[Path]:
    """
    ワイルドカードパターンでPythonファイルを検索
    """
    file_list = []
    patterns_list = [p.strip() for p in patterns.replace(',', ' ').split() if p.strip()]

    for pattern in patterns_list:
        for file_path in Path(base_dir).glob(pattern):
            if file_path.suffix == '.py':
                file_list.append(file_path)

    return sorted(list(set(file_list)))  # 重複排除してソート

def execute_python_file(file_path: Path) -> Tuple[str, str, bool]:
    """
    Pythonファイルを実行して stdout と stderr を取得
    """
    try:
        result = subprocess.run(
            [sys.executable, str(file_path)],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.stdout, result.stderr, result.returncode == 0
    except subprocess.TimeoutExpired:
        return '', 'Timeout: 実行が10秒以上かかりました', False
    except Exception as e:
        return '', f'Error: {str(e)}', False

def extract_comments(code: str) -> List[Tuple[int, str]]:
    """
    コード内のコメントを抽出（行番号付き）
    """
    comments = []
    for i, line in enumerate(code.split('\n'), 1):
        stripped = line.strip()
        if stripped.startswith('#'):
            # 先頭の#を削除してコメント内容を取得
            comment_text = stripped[1:].strip()
            comments.append((i, comment_text))
    return comments

def extract_repl_comments(code: str) -> List[Dict]:
    """
    REPL形式のコメント（>>> で始まる実行例）を抽出
    例：
    # >>> x = 5
    # >>> print(x)
    # 5
    """
    lines = code.split('\n')
    repl_blocks = []
    current_block = None

    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith('# >>>'):
            # 新しいREPL実行行の開始
            if current_block:
                repl_blocks.append(current_block)
            current_block = {
                'start_line': i + 1,
                'commands': [stripped[5:].strip()],  # '# >>>' を除去
                'expected_outputs': []
            }
        elif current_block and stripped.startswith('# ') and not stripped.startswith('# >>>'):
            # 期待出力
            output = stripped[2:].strip()
            if output:  # 空行は無視
                current_block['expected_outputs'].append(output)
        elif current_block and not stripped.startswith('#'):
            # REPL ブロック終了
            repl_blocks.append(current_block)
            current_block = None

    if current_block:
        repl_blocks.append(current_block)

    return repl_blocks

def verify_repl_comment(command: str, expected_output: str, actual_output: str) -> bool:
    """
    REPL コマンドの期待出力が実際の出力に含まれているか検証
    """
    actual_lines = actual_output.strip().split('\n')

    # 期待出力を検索
    for line in actual_lines:
        if expected_output in line or line.strip() == expected_output.strip():
            return True

    return False

def check_comment_validity(code: str, output: str, comments: List[Tuple[int, str]]) -> List[Dict]:
    """
    コメントが実行結果と一致しているか検証
    REPL形式のコメントを優先的に検証
    """
    results = []
    repl_blocks = extract_repl_comments(code)

    # REPL形式のコメントを検証
    for block in repl_blocks:
        for i, expected in enumerate(block['expected_outputs']):
            is_valid = verify_repl_comment(
                block['commands'][0] if block['commands'] else '',
                expected,
                output
            )
            results.append({
                'line': block['start_line'],
                'comment': f"REPL: {' → '.join(block['commands'])} → {expected}",
                'valid': is_valid,
                'type': 'repl'
            })

    # 通常のコメント（REPL形式でないもの）
    repl_lines = {b['start_line'] for b in repl_blocks}
    for line_num, comment_text in comments:
        if line_num not in repl_lines:
            # 説明的なコメントは、その後のコード行と関連があるかで判定
            # ここでは、詳細な検証を行わず、存在を記録するのみ
            results.append({
                'line': line_num,
                'comment': comment_text,
                'valid': None,  # 自動判定しない
                'type': 'descriptive'
            })

    return results

def format_report(file_path: Path, output: str, stderr: str, success: bool, comment_results: List[Dict]) -> str:
    """
    検証結果をチェックリスト形式でフォーマット
    """
    report = []
    report.append(f"[File] {file_path.name}")

    # 実行ステータス
    if success:
        report.append("  Status: OK (execution successful)")
    else:
        report.append(f"  Status: ERROR")
        report.append(f"    {stderr}")
        return '\n'.join(report)

    # 実行出力
    output_preview = output[:200] + ('...' if len(output) > 200 else '')
    report.append(f"  Output:")
    for line in output_preview.split('\n')[:3]:
        if line.strip():
            report.append(f"    {line}")

    # コメント検証結果
    report.append("  Validation:")

    # REPL形式のコメントと説明的なコメントを分離
    repl_results = [r for r in comment_results if r['type'] == 'repl']
    desc_results = [r for r in comment_results if r['type'] == 'descriptive']

    if repl_results:
        report.append("    [REPL Comments]")
        for result in repl_results:
            status = "OK" if result['valid'] else "MISMATCH"
            report.append(f"      [{status}] L{result['line']}: {result['comment']}")

    if desc_results:
        report.append("    [Descriptive Comments]")
        for result in desc_results:
            report.append(f"      [INFO] L{result['line']}: {result['comment']}")

    if not comment_results:
        report.append("    No comments found")

    return '\n'.join(report)

def main():
    """
    メイン処理
    """
    if len(sys.argv) < 2:
        print("使用方法: python validate_code.py <file_pattern> [file_pattern2 ...]")
        print("例: python validate_code.py chapter2/chapter2.1.py")
        print("例: python validate_code.py 'chapter*.py'")
        sys.exit(1)

    patterns = ' '.join(sys.argv[1:])
    base_dir = os.getcwd()

    # ファイルを検索
    files = find_python_files(patterns, base_dir)

    if not files:
        print(f"❌ パターン '{patterns}' に該当するPythonファイルが見つかりません")
        sys.exit(1)

    print(f"📋 検証対象: {len(files)}個のファイル\n")

    # 各ファイルを検証
    all_results = []
    for file_path in files:
        print(f"処理中: {file_path}")

        # ファイルの内容を読み込み
        with open(file_path, 'r', encoding='utf-8') as f:
            code = f.read()

        # コードを実行
        output, stderr, success = execute_python_file(file_path)

        # コメントを抽出
        comments = extract_comments(code)

        # コメントの妥当性を検証
        comment_results = []
        if success and comments:
            comment_results = check_comment_validity(code, output, comments)

        # レポートをフォーマット
        report = format_report(file_path, output, stderr, success, comment_results)

        all_results.append({
            'file': str(file_path),
            'success': success,
            'output': output,
            'stderr': stderr,
            'comments': comment_results,
            'report': report
        })

        print(report)
        print()

    # JSON形式でも出力（後処理用）
    temp_json_file = 'validation_results.json'
    with open(temp_json_file, 'w', encoding='utf-8') as f:
        json.dump(all_results, f, ensure_ascii=False, indent=2)

    # サマリー
    successful = sum(1 for r in all_results if r['success'])
    print(f"\n📊 サマリー")
    print(f"├─ 検証済みファイル: {len(all_results)}")
    print(f"├─ 実行成功: {successful}")
    print(f"└─ 実行失敗: {len(all_results) - successful}")

    # 一時ファイルを削除
    try:
        if os.path.exists(temp_json_file):
            os.remove(temp_json_file)
    except Exception as e:
        pass  # 削除失敗時は無視

if __name__ == '__main__':
    main()
