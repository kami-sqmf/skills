#!/bin/bash
# 從YouTube影片下載字幕
# 用法: ./download_subtitles.sh <YouTube_URL> [輸出目錄]
# 優先下載人工字幕，無人工字幕則下載自動生成字幕
# 語言優先順序：中文 > 英文 > 其他
# 輸出 SRT 或 VTT（YouTube 通常只提供 VTT），兩種格式 srt_to_transcript.py 都能處理

set -e

URL="$1"
OUTPUT_DIR="${2:-.}"

if [ -z "$URL" ]; then
    echo "用法: ./download_subtitles.sh <YouTube_URL> [輸出目錄]"
    exit 1
fi

mkdir -p "$OUTPUT_DIR"

# 每次嘗試先下載到獨立的臨時目錄，確保只認本次新下載的檔案
WORK_DIR=$(mktemp -d)
trap 'rm -rf "$WORK_DIR"' EXIT

# 用法: try_download <yt-dlp字幕引數> <語言列表>
# 下載成功則把字幕移到輸出目錄並列印路徑，否則返回非零
try_download() {
    rm -rf "${WORK_DIR:?}"/*
    yt-dlp "$1" --sub-langs "$2" --sub-format "srt/vtt/best" --skip-download \
        -o "$WORK_DIR/%(title)s" "$URL" >/dev/null 2>&1 || true
    local file
    file=$(find "$WORK_DIR" -type f \( -name "*.srt" -o -name "*.vtt" \) | head -1)
    [ -n "$file" ] || return 1
    mv "$file" "$OUTPUT_DIR/"
    echo "$OUTPUT_DIR/$(basename "$file")"
}

echo ">>> 檢查可用字幕..."
yt-dlp --list-subs --no-download "$URL" 2>/dev/null | tail -20 || true

echo ""
echo ">>> 嘗試下載人工字幕（中文優先）..."

# 嘗試1: 人工中文字幕
if FOUND=$(try_download --write-subs "zh-Hans,zh-Hant,zh,zh-CN,zh-TW"); then
    echo "✅ 下載成功: $FOUND"
    exit 0
fi

# 嘗試2: 人工英文字幕
echo ">>> 無中文人工字幕，嘗試英文..."
if FOUND=$(try_download --write-subs "en,en-US,en-GB"); then
    echo "✅ 下載成功: $FOUND"
    exit 0
fi

# 嘗試3: 自動生成字幕（中文優先）
echo ">>> 無人工字幕，嘗試自動生成字幕..."
if FOUND=$(try_download --write-auto-subs "zh-Hans,zh,en"); then
    echo "✅ 自動字幕下載成功: $FOUND"
    exit 0
fi

echo "❌ 未找到任何可用字幕"
exit 1
