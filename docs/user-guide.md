# Roadmap Generator 利用ガイド / User guide

## 日本語

生成はお使いのAIで行います。Web原典を開けること、長い指示を読めること、HTMLをファイルとして保存できることが前提です。Python 3を実行できれば同梱の描画処理を利用できます。閲覧者にはブラウザだけで十分です。

1. **最短の方法**　紹介サイトの「自己完結型Prompt」を取得。新しいチャットに全文を貼るか、ファイルを添付して「このファイルを生成手順として使ってください」と送ります。次に「月の満ち欠け」のように題名だけを送ります。長文制限がある場合は参照型を試してください。
2. **参照型**　「参照型Prompt」と「参照資料 ZIP」を取得。同じ会話でZIPを添付し、Prompt本文を送ります。ZIPを展開できないAIでは展開済みの全ファイルを相対位置が分かる形で渡します。資料が読めたらテーマ名を送ります。
3. **Skill**　Skill ZIPを展開し、直下にSKILL.mdがある roadmap-generator フォルダを丸ごと環境のSkill探索先へ置きます。既存版は先に退避してください。例えばプロジェクトの .agents/skills を探索する環境なら .agents/skills/roadmap-generator/SKILL.md となります。必要に応じて再読み込みし、一覧から roadmap-generator を選択、または明示的に呼び出してから「認知科学」などと入力。ZIP直接登録の可否は環境ごとに異なります。

### 地図の読み方

HTMLをダウンロードし、プレビューで操作できなければブラウザで開きます。段階は上から下へ進みます。各項目の番号は位置の目印です。実線の矢印はその課題に必要な技能で、複数ある場合はすべてを使います。破線は推奨順、点線は並行して読める関連です。

World Modelsなら「41 モデル予測制御」を選び、前提を確認してから51と53の課題を比較してください。「戻る」は直前の項目、「閉じる」またはEscは地図へ戻ります。目的を選ぶと必須の経路と任意の予習が分かれます。「すべての経路」で解除。モバイルでは地図の横スクロールと「一覧」が使えます。「案内」には範囲・資料一覧があります。習得チェックは再読み込みでリセット。印刷時には項目別の関係と課題を出力します。

### 検証範囲と注意

日本語の同梱雛形をPython 3で描画し、macOS上のChromeで検査。生成用の指示は日本語で、会話言語での出力を指示します。英語HTMLの生成、各製品での登録・自動起動、実機スマートフォン、他ブラウザは未検証。資料が開けない場合は未調査の箇所を確認してください。AIが提案する経路は履修規定とは異なる場合があります。参照先の更新や提供終了もあります。信頼できるHTMLだけを開いてください。

## English

Use an AI that can read long instructions, open primary sources on the web and deliver files. Python 3 is useful for the bundled renderer. The site only hosts examples and downloads.

Choose one setup method.

- **Standalone** — Paste the complete standalone prompt in a fresh chat or attach it and ask the AI to follow it. Send just a topic next, such as “Lunar phases”.
- **Prompt + references** — Attach the Skill ZIP and paste the reference prompt in the same chat. If the AI cannot unpack archives, supply the extracted files with their relative paths. Send your topic when the files are available.
- **Skill** — Extract the ZIP. Place the entire roadmap-generator folder in the skill directory recognized by your client. For a client that discovers .agents/skills in a project, the resulting path is .agents/skills/roadmap-generator/SKILL.md. Back up any previous copy. Reload if needed, explicitly select roadmap-generator, then send the topic.

Save the returned HTML and open it in a browser. Read downward. Solid arrows are requirements for the given exercise, dashed arrows suggest order and dotted lines connect related ideas. Select a node to explore its incoming and outgoing links, exercises and sources. In the Japanese examples, すべての経路 resets the goal, 一覧 opens the small-screen list, 案内 shows scope and sources, 戻る revisits a node and 閉じる closes details. Progress lasts until reload. Printing gives a text version. External readings require internet access.

The supplied prompts and examples are Japanese. The instructions request output in the conversation language. The Japanese template was tested with Python 3 and Chrome on macOS. English output, product-specific installation, automatic activation, physical phones and other browsers remain unverified. Confirm AI-generated claims against the sources. Open only trusted HTML.
