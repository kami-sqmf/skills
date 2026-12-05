#!/usr/bin/env python3
"""
合併各路調研底稿，生成採集階段結束時給使用者看的摘要表格。
掃描 references/research/ 下的 01-06 檔案，統計每一路的來源數量、一手/二手佔比、
關鍵發現，以及「和先驗不一樣的地方」各有幾條（推翻 / 加深 / 新增）。

用法:
    python3 merge_research.py <skill目錄路徑>

示例:
    python3 merge_research.py .claude/skills/elon-musk-perspective

輸出: 列印markdown格式的摘要表格到stdout
"""

import sys
import re
from pathlib import Path

# Windows 的 GBK 控制台打不出表格線和中文，統一成 UTF-8
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

AGENTS = {
    '01-writings': '著作',
    '02-conversations': '對話',
    '03-expression-dna': '表達',
    '04-external-views': '他者',
    '05-decisions': '決策',
    '06-timeline': '時間線',
}


def count_sources(content: str) -> dict:
    """統計來源數量和一手/二手佔比"""
    # 計算URL數量作為來源數
    urls = re.findall(r'https?://[^\s\)]+', content)

    # 檢測一手/二手標記
    primary_markers = len(re.findall(r'一手|primary|本人|原文|原始|直接引用', content, re.IGNORECASE))
    secondary_markers = len(re.findall(r'二手|secondary|轉述|總結|評論|分析', content, re.IGNORECASE))

    return {
        'url_count': len(urls),
        'unique_urls': len(set(urls)),
        'primary_markers': primary_markers,
        'secondary_markers': secondary_markers,
    }


def extract_key_findings(content: str, max_items: int = 3) -> list[str]:
    """提取關鍵發現（取前幾個二級標題或加粗項）"""
    # 嘗試提取##標題
    headings = re.findall(r'^##\s+(.+)$', content, re.MULTILINE)
    if headings:
        return headings[:max_items]

    # fallback: 提取加粗項
    bolds = re.findall(r'\*\*(.+?)\*\*', content)
    if bolds:
        return bolds[:max_items]

    # fallback: 取前3個非空行
    lines = [l.strip() for l in content.split('\n') if l.strip() and not l.startswith('#')]
    return [l[:50] + '...' if len(l) > 50 else l for l in lines[:max_items]]


def count_surprises(content: str) -> dict:
    """數「和先驗不一樣的地方」一段裡推翻/加深/新增各幾條。"""
    m = re.search(r'^#+\s*.*(?:和先驗不一樣|先驗).*$', content, re.MULTILINE)
    if not m:
        return None
    tail = content[m.end():]
    nxt = re.search(r'^#{1,2}\s+\S', tail, re.MULTILINE)
    seg = tail[:nxt.start()] if nxt else tail
    items = [l for l in seg.split('\n') if re.match(r'^\s*(?:[-*+]|\d+[.、)])\s+\S', l)]
    if not items:
        # 寫成表格的：數表頭和分隔線之外的行
        rows = [l for l in seg.split('\n') if l.strip().startswith('|')]
        items = [l for l in rows[2:] if not re.match(r'^\s*\|[\s:|-]+\|\s*$', l)]
    return {
        '推翻': sum(1 for l in items if '推翻' in l),
        '加深': sum(1 for l in items if '加深' in l),
        '新增': sum(1 for l in items if '新增' in l),
        'total': len(items),
    }


def find_contradictions(files: dict[str, str]) -> list[str]:
    """簡單檢測跨檔案矛盾（同一關鍵詞出現不同判斷）"""
    contradictions = []
    # 檢測「但是」「然而」「相反」「矛盾」等矛盾標記
    for name, content in files.items():
        matches = re.findall(r'(?:矛盾|相反|但實際上|然而.*?不同|爭議).{0,100}', content)
        for m in matches:
            contradictions.append(f"{AGENTS.get(name, name)}: {m[:80]}")
    return contradictions[:5]  # 最多5條


def main():
    if len(sys.argv) < 2:
        print("用法: python3 merge_research.py <人物Skill目錄>（含 references/research/ 的那一層）")
        sys.exit(1)

    skill_dir = Path(sys.argv[1])
    research_dir = skill_dir / 'references' / 'research'
    # 直接傳了 research 目錄也認
    if not research_dir.exists() and skill_dir.name == 'research' and skill_dir.is_dir():
        research_dir = skill_dir

    if not research_dir.exists():
        print(f"❌ 目錄不存在: {research_dir}")
        sys.exit(1)

    files = {}
    rows = []
    surprises = {'推翻': 0, '加深': 0, '新增': 0, 'total': 0}
    no_surprise_section = []
    total_sources = 0
    total_primary = 0
    total_secondary = 0
    missing = []

    for key, label in AGENTS.items():
        md_file = research_dir / f"{key}.md"
        if not md_file.exists():
            missing.append(label)
            rows.append(f"│ {label:<12} │ {'❌ 缺失':<8} │ {'—':<24} │")
            continue

        content = md_file.read_text(encoding='utf-8')
        files[key] = content
        stats = count_sources(content)
        findings = extract_key_findings(content)
        sp = count_surprises(content)
        if sp is None:
            no_surprise_section.append(label)
        else:
            for k in surprises:
                surprises[k] += sp[k]

        total_sources += stats['unique_urls']
        total_primary += stats['primary_markers']
        total_secondary += stats['secondary_markers']

        findings_str = ', '.join(findings) if findings else '—'
        if len(findings_str) > 40:
            findings_str = findings_str[:37] + '...'

        rows.append(f"│ {label:<12} │ {stats['unique_urls']:<8} │ {findings_str:<24} │")

    # 升級或補搜時新加的底稿（07-xxx.md 及以後）：只把「和先驗不一樣的地方」計入
    for md_file in sorted(research_dir.glob('[0-9][0-9]-*.md')):
        if md_file.stem in AGENTS or md_file.stem.startswith('00-'):
            continue
        sp = count_surprises(md_file.read_text(encoding='utf-8'))
        if sp is not None:
            for k in surprises:
                surprises[k] += sp[k]

    # 矛盾檢測
    contradictions = find_contradictions(files)

    # 輸出
    print("┌──────────────┬──────────┬──────────────────────────┐")
    print("│ 調研分路      │ 來源數量  │ 關鍵發現                  │")
    print("├──────────────┼──────────┼──────────────────────────┤")
    for row in rows:
        print(row)
    print("├──────────────┼──────────┼──────────────────────────┤")

    primary_ratio = f"{total_primary}/{total_primary + total_secondary}" if (total_primary + total_secondary) > 0 else "未標記"
    print(f"│ 總來源數      │ {total_sources:<8} │ 一手佔比: {primary_ratio:<15} │")

    if contradictions:
        print(f"│ 矛盾點        │ {len(contradictions)}處      │ {contradictions[0][:24]:<24} │")
    else:
        print(f"│ 矛盾點        │ 0處      │ {'—':<24} │")

    if missing:
        print(f"│ 資訊不足維度   │ {len(missing)}個      │ {', '.join(missing):<24} │")
    else:
        print(f"│ 資訊不足維度   │ 無       │ {'—':<24} │")

    print("└──────────────┴──────────┴──────────────────────────┘")

    print(f"\n和先驗不一樣的地方：共 {surprises['total']} 條（推翻 {surprises['推翻']} / 加深 {surprises['加深']} / 新增 {surprises['新增']}）")
    if no_surprise_section:
        print(f"⚠️ 這幾路底稿末尾沒有「和先驗不一樣的地方」一段: {', '.join(no_surprise_section)}")
    if surprises['total'] < 8:
        print("⚠️ 不到 8 條，說明還在複述常識：換更深的來源（長訪談原文、早期文章、當事人回憶、批評文章）再找")
    if not (research_dir / '00-prior.md').exists():
        print("⚠️ 沒有 00-prior.md（先驗快照），無從判斷哪些是增量")
    if not (research_dir / 'holdout.md').exists():
        print("提醒：還沒有 holdout.md。提煉之前挑 3–5 件一手材料封存，留作驗證的考題")

    # 總結
    if total_sources < 10:
        print("\n⚠️ 總來源數 <10，建議降低期望或補充調研")
    if missing:
        print(f"\n⚠️ 缺失維度: {', '.join(missing)}，建議補充或在誠實邊界中標註")


if __name__ == '__main__':
    main()
