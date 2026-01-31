#!/bin/bash
cd "$(dirname "$0")"
echo "=== セットアップを開始します ==="

# 1. Pythonの確認
if ! command -v python3 &> /dev/null; then
    echo "エラー: Python3が見つかりません。"
    echo "公式サイト(https://www.python.org/downloads/macos/)からインストールしてください。"
    read -p "キーを押して終了..."
    exit 1
fi

# 2. FFmpegの確認・インストール
if ! command -v ffmpeg &> /dev/null; then
    echo "FFmpegが見つかりません。インストールを試みます..."
    if command -v brew &> /dev/null; then
        echo "Homebrewを使ってFFmpegをインストールします..."
        brew install ffmpeg
    else
        echo "⚠️  注意: Homebrewが見つかりませんでした。"
        echo "自動インストールできませんでした。手動でFFmpegをインストールしてください。"
        echo "方法: ターミナルで 'brew install ffmpeg' を実行するなど"
    fi
else
    echo "FFmpegは既にインストールされています。"
fi

echo "3. Pythonライブラリをインストール中..."
python3 -m pip install -r requirements.txt

echo ""
echo "=== 完了しました！ ==="
echo "今後は 'run_mac.command' を使ってアプリを起動できます。"
read -p "キーを押して終了..."
