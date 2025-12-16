# Simple Video Transcriber (GUI) 🎥📝

動画ファイルをドラッグ＆ドロップ（または選択）するだけで、AIが自動で文字起こしを行い、字幕ファイル（.srt）を生成するWindowsデスクトップアプリです。
エンジンには **OpenAI Whisper** を使用しており、高精度な文字起こしが可能です。

![Python](https://img.shields.io/badge/Python-3.12-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Whisper](https://img.shields.io/badge/AI-OpenAI%20Whisper-orange)

## ✨ 特徴
- **完全ローカル動作**: データが外部に送信されないため、プライバシーも安心。無料で使用可能。
- **GUI操作**: コマンドライン不要。直感的な操作画面。
- **多言語対応**: 日本語だけでなく、英語などの文字起こしにも対応。
- **SRT出力**: Adobe Premiere Pro や YouTube にそのまま読み込める字幕ファイルを生成。

## 🛠️ 技術スタック
- **言語**: Python 3.12
- **GUI**: Tkinter (Standard Library)
- **AI Model**: [openai-whisper](https://github.com/openai/whisper)
- **Audio Processing**: FFmpeg
- **Build Tool**: PyInstaller

## 🚀 使い方

### 方法A: 実行ファイルを使用する場合 (推奨)
GitHubの **[Releases]** ページから最新のzipファイルをダウンロード・解凍し、中の `TranscribeApp.exe` を起動してください。
(※ まだリリースページがない場合は、下の「開発者向け」の手順で自分でビルドする必要があります)

1. `TranscribeApp.exe` を起動します。
2. 動画ファイルを選択します。
3. [GO] ボタンを押すと文字起こしが始まります。
4. 完了すると保存ダイアログが表示され、`.srt` ファイルが出力されます。

### 方法B: ソースコードから実行する場合
Python環境がある方は、ソースコードを直接実行することもできます。

```bash
# 1. 依存ライブラリのインストール
pip install -r requirements.txt

# 2. アプリの起動
python gui_app.py
```

## 💻 開発者向け (ビルド方法)

### 必要要件
- Python 3.10+
- FFmpeg (パスが通っていること)

### セットアップ
```bash
# リポジトリのクローン
git clone https://github.com/yourusername/simple-video-transcriber.git
cd simple-video-transcriber

# 依存関係のインストール
pip install -r requirements.txt
```

### 起動
```bash
python gui_app.py
```

### exe化 (Windows)
```bash
pyinstaller --clean -y --name "TranscribeApp" --windowed --onedir gui_app.py
```

## 📝 ライセンス
This project is licensed under the MIT License - see the LICENSE file for details.
