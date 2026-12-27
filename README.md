# Roadmap Generator

**From Topic to Roadmap.**　[Live examples](https://aokikenichi.github.io/roadmap-generator/) · [English](#english) · [利用ガイド / User guide](docs/user-guide.md)

学びたいテーマをAIに伝えると、原典と教材を調べ、学習項目と前提関係をたどれる単一HTMLを生成するためのSkillとPromptです。まず地図を見て、気になる項目を選んでから解説や演習を開けます。

## 利用方法

**参照型（Reference Edition）**　Codexなどで関連ファイルを使う場合は [roadmap-generator.zip](https://aokikenichi.github.io/roadmap-generator/downloads/roadmap-generator.zip) を展開し、フォルダ一式をプロジェクトの `.agents/skills/` に配置します。`.agents/skills/roadmap-generator/SKILL.md` が目印です。[Codex CLI・IDE拡張](https://developers.openai.com/codex/skills/)では `$` でSkillを選び、`$roadmap-generator 月の満ち欠け` のように入力します。表示されないときはフォルダの二重配置を確認し、再起動してください。既存版は退避してから更新します。

**自己完結型（Standalone Edition）**　通常のAIチャットでは [Get Started](https://aokikenichi.github.io/roadmap-generator/#start) で「Promptをコピー」を選び、新しいチャットに貼り付けて送信。次に「月の満ち欠け」などテーマ名だけを送ります。長文の貼り付けが難しければ [roadmap-generator-standalone.md](https://aokikenichi.github.io/roadmap-generator/downloads/roadmap-generator-standalone.md) を添付し「この指示に従ってください」と伝えます。SKILL.mdや別の資料は不要です。

どちらもWeb調査とHTML生成に対応するAIを使用し、生成されたHTMLを保存してブラウザで開きます。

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

- **Reference Edition** — Extract [roadmap-generator.zip](https://aokikenichi.github.io/roadmap-generator/downloads/roadmap-generator.zip) into the project's `.agents/skills/` folder. Check for `.agents/skills/roadmap-generator/SKILL.md`. In Codex CLI or the IDE extension, type `$`, select the skill and enter your topic, for example `$roadmap-generator Lunar phases`.
- **Standalone Edition** — Select **Copy prompt** in [Get Started](https://aokikenichi.github.io/roadmap-generator/#start). Paste into a new AI chat and send. Next, send only the topic. If the message is too long, attach [roadmap-generator-standalone.md](https://aokikenichi.github.io/roadmap-generator/downloads/roadmap-generator-standalone.md) and ask the AI to follow it. No other files are needed.

Use an AI with web access and file output. Open the returned UTF-8 HTML file in a browser. CSS, SVG, scripts and content are embedded. External readings need internet access. Progress resets on reload.

The bundled Japanese renderer was tested with Python 3 and desktop Chrome on macOS. Installation, automatic activation, English generation, other browsers and physical phones remain unverified. Check AI claims against the original sources. Future releases will update links, learning paths and accessibility. [MIT License](LICENSE). See the [bilingual guide](docs/user-guide.md).

**Fun is All You Need.**
