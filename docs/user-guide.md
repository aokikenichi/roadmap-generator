# Roadmap Generator 利用ガイド / User guide

## 日本語

生成はお使いのAIで行います。Web原典を開けること、長い指示を読めること、HTMLをファイルとして保存できることが前提です。Python 3を実行できれば同梱の描画処理を利用できます。閲覧者にはブラウザだけで十分です。

**参照型（Reference Edition）**　Codexなどで関連ファイルを使う場合は [roadmap-generator.zip](https://aokikenichi.github.io/roadmap-generator/downloads/roadmap-generator.zip) を展開し、フォルダ一式をプロジェクトの `.agents/skills/` に配置します。`.agents/skills/roadmap-generator/SKILL.md` が目印です。[Codex CLI・IDE拡張](https://developers.openai.com/codex/skills/)では `$` でSkillを選び、`$roadmap-generator 月の満ち欠け` のように入力します。表示されないときはフォルダの二重配置を確認し、再起動してください。既存版は退避してから更新します。

**自己完結型（Standalone Edition）**　通常のAIチャットでは [Get Started](https://aokikenichi.github.io/roadmap-generator/#start) で「Promptをコピー」を選び、新しいチャットに貼り付けて送信。次に「月の満ち欠け」などテーマ名だけを送ります。長文の貼り付けが難しければ [roadmap-generator-standalone.md](https://aokikenichi.github.io/roadmap-generator/downloads/roadmap-generator-standalone.md) を添付し「この指示に従ってください」と伝えます。SKILL.mdや別の資料は不要です。

どちらもWeb調査とHTML生成に対応するAIを使用し、生成されたHTMLを保存してブラウザで開きます。

### 地図の読み方

HTMLをダウンロードし、プレビューで操作できなければブラウザで開きます。段階は上から下へ進みます。各項目の番号は位置の目印です。実線の矢印はその課題に必要な技能で、複数ある場合はすべてを使います。破線は推奨順、点線は並行して読める関連です。

World Modelsなら「41 モデル予測制御」を選び、前提を確認してから51と53の課題を比較してください。「戻る」は直前の項目、「閉じる」またはEscは地図へ戻ります。目的を選ぶと必須の経路と任意の予習が分かれます。「すべての経路」で解除。モバイルでは地図の横スクロールと「一覧」が使えます。「案内」には範囲・資料一覧があります。習得チェックは再読み込みでリセット。印刷時には項目別の関係と課題を出力します。

### 検証範囲と注意

日本語の同梱雛形をPython 3で描画し、macOS上のChromeで検査。生成用の指示は日本語で、会話言語での出力を指示します。英語HTMLの生成、各製品での登録・自動起動、実機スマートフォン、他ブラウザは未検証。資料が開けない場合は未調査の箇所を確認してください。AIが提案する経路は履修規定とは異なる場合があります。参照先の更新や提供終了もあります。信頼できるHTMLだけを開いてください。

## English

Use an AI that can read long instructions, open primary sources on the web and deliver files. Python 3 is useful for the bundled renderer. The site only hosts examples and downloads.

Choose one setup method.

- **Reference Edition** — Extract [roadmap-generator.zip](https://aokikenichi.github.io/roadmap-generator/downloads/roadmap-generator.zip) into the project's `.agents/skills/` folder. Check for `.agents/skills/roadmap-generator/SKILL.md`. In Codex CLI or the IDE extension, type `$`, select the skill and enter your topic, for example `$roadmap-generator Lunar phases`.
- **Standalone Edition** — Select **Copy prompt** in [Get Started](https://aokikenichi.github.io/roadmap-generator/#start). Paste into a new AI chat and send. Next, send only the topic. If the message is too long, attach [roadmap-generator-standalone.md](https://aokikenichi.github.io/roadmap-generator/downloads/roadmap-generator-standalone.md) and ask the AI to follow it. No other files are needed.

Save the returned HTML and open it in a browser. Read downward. Solid arrows are requirements for the given exercise, dashed arrows suggest order and dotted lines connect related ideas. Select a node to explore its incoming and outgoing links, exercises and sources. In the Japanese examples, すべての経路 resets the goal, 一覧 opens the small-screen list, 案内 shows scope and sources, 戻る revisits a node and 閉じる closes details. Progress lasts until reload. Printing gives a text version. External readings require internet access.

The supplied prompts and examples are Japanese. The instructions request output in the conversation language. The Japanese template was tested with Python 3 and Chrome on macOS. English output, product-specific installation, automatic activation, physical phones and other browsers remain unverified. Confirm AI-generated claims against the sources. Open only trusted HTML.
