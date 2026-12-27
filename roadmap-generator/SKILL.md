---
name: roadmap-generator
description: 任意のテーマをWeb調査し、学習経路・前提関係のロードマップを単一HTMLで作る依頼に使用。Generate an illustrated HTML knowledge roadmap from a topic. 製品リリース日程や単なる要約には使わない。
---
# From Topic to Roadmap
テーマ単独なら学習段階と依存を線でたどれるLearning Roadmapが主図。別の図を明示された時だけ変更。題名未着ならテーマ名を待つ。
[12工程](docs/generation-process.md)を順に実行。[調査](frameworks/research-framework.md)・[構造](frameworks/knowledge-structures.md)・[選択](frameworks/selection-guide.md)で対象を新規調査し課題と辺を作る。[視覚](frameworks/visual-patterns.md)と[HTML仕様](docs/html-specification.md)で実装。[図例](templates/figure.md)と[実装例](templates/usage.md)は任意。[品質](frameworks/quality-criteria.md)で実物を検証し修正後、閲覧可能なHTMLを直接渡す。

## Roadmap First
初期画面の主役は学習項目・段階・依存線。コンパクトな題名、目的選択、短い線種凡例だけを図に添える。統計、大きな題字、常設の解説欄を置かない。項目選択で初めて詳細を開き、前提と発展先・理由・未習・課題・教材・習得チェックを連動。閉じると地図に戻す。全体説明・調査範囲・方法・不確実性・原典一覧・使い方と補助図は操作時にだけ表示。狭幅でも接続線を保ち、図内スクロールと段別一覧から同じ詳細へ移動可能にする。段数・列数は内容で決める。必須と任意の予習を区別する。利用言語に合わせてHTMLのlang、操作名、定型文も翻訳する。

小規模な図には[共通雛形](templates/map.html)と[置換方法](templates/usage.md)を優先。
