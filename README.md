# 🎵 MP4 to MP3 変換ツール

動画ファイル（MP4）から音声（MP3）を取り出す、シンプルなデスクトップアプリです。  
ドラッグ＆ドロップで簡単に使えます。

---

## ⬇️ ダウンロード

**[→ 最新版をダウンロードする](https://github.com/kenjungjung/mp4-to-mp3/releases/latest)**

| OS | ファイル | 備考 |
|----|---------|------|
| Windows | `MP4toMP3.exe` | ダブルクリックで起動 |
| macOS | `MP4toMP3-mac.zip` | 解凍して .app を開く |

---

## 📋 使い方

### ステップ 1：ffmpeg をインストールする（初回のみ）

このアプリは **ffmpeg** という変換エンジンを使っています。  
お使いのOSに合わせてインストールしてください。

<details>
<summary>🪟 Windows の場合</summary>

1. [https://www.gyan.dev/ffmpeg/builds/](https://www.gyan.dev/ffmpeg/builds/) を開く
2. **ffmpeg-release-essentials.zip** をダウンロード
3. ZIPを解凍し、中の `bin` フォルダのパスをコピーする  
   （例：`C:\ffmpeg\bin`）
4. スタートメニューで「環境変数」と検索 →「システム環境変数の編集」を開く
5. 「環境変数」→ `Path` を選択して「編集」→「新規」でパスを追加 → OK

設定後、**PCを再起動**してください。

</details>

<details>
<summary>🍎 macOS の場合</summary>

ターミナルを開いて以下のコマンドを実行します。

**Homebrew がある場合：**
```bash
brew install ffmpeg
```

**Homebrew がない場合（初めてインストール）：**
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install ffmpeg
```

</details>

---

### ステップ 2：アプリを起動する

- **Windows**：`MP4toMP3.exe` をダブルクリック
- **macOS**：`MP4toMP3.app` をダブルクリック  
  ※ 初回は右クリック →「開く」を選択してください（セキュリティ警告が出る場合）

---

### ステップ 3：変換する

1. MP4ファイルをウィンドウにドラッグ＆ドロップ（または「ファイルを選択」ボタン）
2. 必要に応じて出力先フォルダを変更
3. 「変換開始」ボタンをクリック
4. 完了！ MP3ファイルが同じフォルダに保存されます

---

## ❓ よくある質問

**Q: 「ffmpegが見つかりません」と表示される**  
A: ステップ1のffmpegインストールと再起動をお試しください。

**Q: macOSで「開発元を確認できません」と出る**  
A: 右クリック →「開く」→「開く」ボタンで起動できます。

**Q: 複数ファイルを一度に変換できる？**  
A: はい。複数のMP4を同時にドロップしてまとめて変換できます。

**Q: 変換後の音質は？**  
A: 高音質設定（320kbps相当）で変換されます。

---

## 🛠️ 開発者向け情報

<details>
<summary>ソースからビルドする</summary>

**必要なもの：** Python 3.8以上、ffmpeg

```bash
# 依存インストール
pip install -r requirements.txt

# 開発用に直接起動
python main.py

# Windows向けビルド
.\build_windows.ps1

# macOS向けビルド
bash build_mac.sh
```

</details>

---

## 📄 ライセンス

MIT License
