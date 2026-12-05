#!/usr/bin/env python3
"""
把 SRT／VTT 字幕檔清理成乾淨的純文字逐字稿。
去除時間戳、序號、重複行、HTML標籤，輸出可直接閱讀的文字。

用法:
    python3 srt_to_transcript.py input.srt [output.txt]
    python3 srt_to_transcript.py input.vtt [output.txt]

如果不指定輸出檔案，預設輸出到 input_transcript.txt
"""

import sys
import re
from pathlib import Path

# Windows 的 GBK 控制台打不出 ✅ 和中文，統一成 UTF-8
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass


def clean_srt(content: str) -> str:
    """清洗SRT格式字幕"""
    lines = content.strip().split('\n')
    texts = []

    for line in lines:
        line = line.strip()
        # 跳過序號行（純數字）
        if re.match(r'^\d+$', line):
            continue
        # 跳過時間戳行
        if re.match(r'\d{2}:\d{2}:\d{2}', line):
            continue
        # 跳過空行
        if not line:
            continue
        # 去除HTML標籤
        line = re.sub(r'<[^>]+>', '', line)
        # 去除VTT的position標記
        line = re.sub(r'align:.*$|position:.*$', '', line).strip()
        if line:
            texts.append(line)

    # 去重（自動字幕常有連續重複行）
    deduped = []
    for text in texts:
        if not deduped or text != deduped[-1]:
            deduped.append(text)

    # 合併成段落：連續的短句合併，遇到句末標點或長停頓換行
    result = []
    current = []

    for text in deduped:
        current.append(text)
        # 如果目前累積的文字夠長或遇到句末標點，形成一個段落
        joined = ' '.join(current)
        if len(joined) > 200 or re.search(r'[。！？.!?]$', text):
            result.append(joined)
            current = []

    if current:
        result.append(' '.join(current))

    return '\n\n'.join(result)


def clean_vtt(content: str) -> str:
    """清洗VTT格式字幕（先去掉VTT頭部，然後按SRT邏輯處理）"""
    # 去掉WEBVTT頭部
    content = re.sub(r'^WEBVTT.*?\n\n', '', content, flags=re.DOTALL)
    # 去掉NOTE塊
    content = re.sub(r'NOTE.*?\n\n', '', content, flags=re.DOTALL)
    return clean_srt(content)


def main():
    if len(sys.argv) < 2:
        print("用法: python3 srt_to_transcript.py <input.srt|input.vtt> [output.txt]")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    if not input_path.exists():
        print(f"❌ 檔案不存在: {input_path}")
        sys.exit(1)

    # 預設輸出檔名
    if len(sys.argv) >= 3:
        output_path = Path(sys.argv[2])
    else:
        output_path = input_path.parent / f"{input_path.stem}_transcript.txt"

    # 讀取並檢測格式
    content = input_path.read_text(encoding='utf-8')

    if input_path.suffix.lower() == '.vtt' or content.startswith('WEBVTT'):
        transcript = clean_vtt(content)
    else:
        transcript = clean_srt(content)

    output_path.write_text(transcript, encoding='utf-8')

    # 統計
    word_count = len(transcript)
    line_count = transcript.count('\n') + 1
    print(f"✅ 轉換完成: {output_path}")
    print(f"   字數: {word_count}  段落數: {line_count}")


if __name__ == '__main__':
    main()
