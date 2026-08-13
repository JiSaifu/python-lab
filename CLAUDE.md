# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## リポジトリの目的

本リポジトリは書籍『[入門Python3](https://www.oreilly.co.jp/books/9784873117386/)』(O'Reilly Japan) の学習用リポジトリである。
アプリケーション本体・ビルドシステム・テストスイートは存在せず、章ごとのサンプル/トライアルスクリプトとMarkdownメモの集合になっている。

## 構成

```
PythonLab/
├── chapterN/
│   ├── chapterN.M(.O).py — 章内の1つの節に対応するスタンドアロンスクリプト
│   ├── reviewN.M.py — 該当節の練習問題の回答として作成したスクリプト
│   ├── chapterN.md — その章の日本語メモ。学んだルールや注意点を、実行結果付きの`>>> `形式のREPLトランスクリプトと共に記載している。該当セクションのコードを編集する場合は、この`.md`メモも合わせて更新すること。
│   ├── exercise_chN.md — その章の練習問題をまとめたMarkdownファイル
│   └── answer_book_chN.md — 練習問題の回答をまとめたMarkdownファイル
├── chapterM/
│   ├── chapterM.P.py
│   ├── chapterM.md
│   ├── exercise_chM.md
│   ├── answer_book_chM.md
│   └── ...
└── ...
```

## コードの実行方法

仮想環境、`requirements.txt`、依存関係リストは存在しない。標準ライブラリのみを使用しているため、各スクリプトは以下のように直接実行できる。

```
python chapter7/chapter7.2.py
```

各スクリプトは個別に読んで実行することを想定しており、`print()`で出力した結果を対応する`.md`メモ内のトランスクリプトと比較して確認する形式であり、アサーションによるテストではない。自動テスト、lint設定、CIは存在しない。

## コンテンツ追加・編集時の規約

- 節`N.M`(またはN.M.O形式の複数階層)の新しいサンプルコードは`chapterN/chapterN.M.py`(または`chapterN.M.O.py`)に置く。ドット区切りで統一すること。
- スクリプト内のコメントは日本語で、ある挙動が「なぜ」そうなるのか(ミュータビリティに関する注意点やスライスの境界値など)を説明するもので、既存ファイルのスタイルに合わせる。サンプルコードにコメントを追加する際もこのスタイルを踏襲すること。
- `.md`ファイルは、実際の出力を示すインラインの`>>>`形式REPLトランスクリプトのコードブロックと、示しているルールを説明する箇条書きのプロース(prose)を組み合わせて構成している。新しい項目を追加する際も同じ形式を保つこと。

## git commit規約
- Conventionanl Commits形式を使用
- feat: / fix: / docs: / test: /refactor:
- staged対象は存在しない場合、ユーザーに提示した上で処理を停止する
- すでにstaged対象がある場合、!`git diff --stage`を実施し、実施結果で**日本語で**コミットメッセージを作り、ユーザーに許可/キャンセルの選択肢を提示する
