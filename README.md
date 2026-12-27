# Roadmap Generator

**From Topic to Roadmap.**　[Live examples](https://aokikenichi.github.io/roadmap-generator/) · [English](#english) · [利用ガイド / User guide](docs/user-guide.md)

学びたいテーマをAIに伝えると、原典と教材を調べ、学習項目と前提関係をたどれる単一HTMLを生成するためのSkillとPromptです。まず地図を見て、気になる項目を選んでから解説や演習を開けます。

## 最短で試す

1. [自己完結型Prompt](prompts/roadmap-generator-standalone.md)を保存し、Web調査とファイル出力に対応するAIに指示文として読み込ませます。
2. 次の発言で「月の満ち欠け」などテーマ名だけを送ります。
3. 生成されたHTMLを保存してブラウザで開きます。地図上で目標を選び、必要な技能を逆にたどってください。

**Skill版**　[配布ZIP](downloads/roadmap-generator.zip)を展開し、roadmap-generator フォルダごと対応する探索先へ設置します。[Codexのプロジェクト設定例](https://developers.openai.com/codex/skills/)では `.agents/skills/roadmap-generator/SKILL.md` となるように配置し、Skillを明示選択してテーマ名を入力します。既存の同名フォルダは退避してください。

**参照型**　[指示文](prompts/roadmap-generator.md)と上記ZIPまたは[展開済み資料](roadmap-generator/)一式を同じチャットで読み込ませ、続けて題名を送ります。

## 生成事例

[紹介サイト](https://aokikenichi.github.io/roadmap-generator/)と下記HTMLは保存してブラウザで開けます。GitHubのファイル表示ではソースが表示されます。サイトごと開く場合は docs の構成を保ってください。

|学習地図|試せること|
|---|---|
|[World Models](examples/world-models.html)|モデル予測制御から二つの計画手法を比較|
|[Humanoid Robotics](examples/humanoid-robotics.html)|身体の部位と制御・認識の対応を探索|
|[Cognitive Science](examples/cognitive-science.html)|色名の課題から実験の設計へ|
|[Japanese Tea Ceremony](examples/japanese-tea-ceremony.html)|客と亭主、茶碗の見方を行き来する|
|[Distributed Systems](examples/distributed-systems.html)|応答がないときの二つの履歴を比較|

## 出力と検証範囲

- UTF-8の単一HTML。CSS、SVG、JavaScript、項目データを内包。外部の教材を開く場合のみ通信が必要です。習得チェックは再読み込みで消えます。
- 実線は課題に必要な前提、破線は推奨順、点線は順序を持たない関連。経路や課題は編集上の提案です。AIによる誤りや出典の更新に注意してください。
- Python 3での雛形出力とmacOSのChromeでの閲覧・操作を確認。Skillの製品別登録、自動起動、英語生成、他ブラウザ、スマートフォン実機は未検証です。
- [変更履歴](CHANGELOG.md)で資料・経路・表示の改訂を管理します。[MIT License](LICENSE)を採用しています。[外部資料について](THIRD_PARTY_NOTICES.md)

## English

Roadmap Generator gives a research-capable AI a method for turning a topic into an interactive learning map. Explore prerequisites, suggested sequences, related ideas, exercises and sources. The Japanese examples above cover five fields.

1. Load the [standalone prompt](prompts/roadmap-generator-standalone.md) as instructions in an AI chat with web access and file output. Send just a topic, for example “Lunar phases”.
2. Alternatively, extract the [Skill ZIP](downloads/roadmap-generator.zip) into your client's skill directory and select roadmap-generator. For the [reference prompt](prompts/roadmap-generator.md), attach that ZIP or the extracted files in the same chat.
3. Open the returned UTF-8 HTML file in a browser. CSS, SVG, scripts and content are embedded. External readings need internet access. Progress resets on reload.

The bundled Japanese renderer was tested with Python 3 and desktop Chrome on macOS. Installation, automatic activation, English generation, other browsers and physical phones remain unverified. Check AI claims against the original sources. Future releases will update links, learning paths and accessibility. [MIT License](LICENSE). See the [bilingual guide](docs/user-guide.md).

**Fun is All You Need.**
