# index.html の作り直し方

元ファイルを直したら、リポジトリ直下で次を実行します。

    python3 build/build-gen.py build index.html

- `gen-body.html` — ページの中身（タブごとの本文・リンク・プロンプト）。文章やリンクはここを直す。
- `build-gen.py` — ページの組み立て（タブ一覧、ヘッダー、収益化の設定欄 window.SITE、CSS追加、スクリプトの日本語化と追加機能）。
- `style.css` — 共通の見た目。`app-en.js` — 共通スクリプト（英語版サイトの build で生成されたもの）。
- 収益化の設定は、生成された index.html の `window.SITE`（build-gen.py 内のテンプレート）。全部空＝無料公開モード。
