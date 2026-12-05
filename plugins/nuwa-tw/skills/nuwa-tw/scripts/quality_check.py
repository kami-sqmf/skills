#!/usr/bin/env python3
"""
機檢一個人物 Skill 的必備件：結構在不在、證據帶沒帶、有沒有會出事故的東西。
它查的是「有沒有」，不是「好不好」——好不好由驗證階段的三項測試回答。

用法:
    python3 quality_check.py <人物Skill目錄 或 SKILL.md 路徑>

每一項輸出 ✓ / ! / ✗ 和原因；✗ 必須修，! 是提醒。有 ✗ 時退出碼為 1。
沒有招式和案例庫的舊版 Skill 會按舊標準檢查，並提示可以升級。
"""

import re
import sys
from pathlib import Path

# Windows 的 GBK 控制台打不出 ✓ 和中文，統一成 UTF-8
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

OK, WARN, BAD = "✓", "!", "✗"

DESC_SOFT = 300    # 產物 description 的建議上限：每個會話都載入，長了燒 token、抬高誤觸發
DESC_HARD = 1024   # 多數宿主的硬上限，超過會報錯
LINES_SOFT = 350   # 核心檔案每次啟用都占上下文
LINES_HARD = 500
MIN_MOVES = 5
MIN_CASES = 6      # 快速檔的下限；標準檔 12、深度檔 20
STD_CASES = 12
MIN_DERIV = 3      # 推導鏈卡：快速檔 3 張、標準檔 6 張、深度檔 10 張
STD_DERIV = 6
ABS_PATH = re.compile(r"(/Users/[^\s/`)]+/|/home/[^\s/`)]+/|\b[A-Za-z]:\\\\?[A-Za-z])")


def split_frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        return {}, text
    fm, body = m.group(1), text[m.end():]
    data = {}
    key = None
    for line in fm.split("\n"):
        km = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if km and not line.startswith(" "):
            key = km.group(1)
            val = km.group(2).strip()
            data[key] = "" if val in ("|", ">", "|-", ">-") else val.strip("\"'")
        elif key and line.startswith(" "):
            data[key] = (data[key] + " " + line.strip()).strip()
    return data, body


def sections(body, level=2):
    """按 ## 標題切段，返回 [(標題, 正文)]。程式碼塊裡的 # 不算標題。"""
    out, title, buf, fence = [], None, [], False
    mark = "#" * level + " "
    for line in body.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        if not fence and line.startswith(mark):
            if title is not None:
                out.append((title, "\n".join(buf)))
            title, buf = line[len(mark):].strip(), []
        else:
            buf.append(line)
    if title is not None:
        out.append((title, "\n".join(buf)))
    return out


def find(secs, pattern):
    rx = re.compile(pattern, re.IGNORECASE)
    for title, text in secs:
        if rx.search(title):
            return title, text
    return None, None


def list_items(text):
    """無序和有序清單項目都算（頂格的）。"""
    return re.findall(r"^(?:[-*+]|\d+[.、)])\s+\S", text, re.MULTILINE)


def has_source(text):
    return bool(re.search(r"——|—\s*\S|出處|https?://|《[^》]+》|\b(19|20)\d{2}\b", text))


def quote_blocks(text):
    blocks, cur = [], []
    for line in text.split("\n"):
        if line.startswith(">"):
            cur.append(line)
        elif cur:
            blocks.append("\n".join(cur))
            cur = []
    if cur:
        blocks.append("\n".join(cur))
    return blocks


class Report:
    def __init__(self):
        self.rows = []

    def add(self, mark, name, msg, fix=""):
        self.rows.append((mark, name, msg, fix))

    def dump(self):
        for mark, name, msg, fix in self.rows:
            print(f"  {mark} {name}：{msg}")
            if fix and mark != OK:
                print(f"      → {fix}")
        bad = sum(1 for r in self.rows if r[0] == BAD)
        warn = sum(1 for r in self.rows if r[0] == WARN)
        print("-" * 56)
        if bad:
            print(f"{bad} 項必須修（✗），{warn} 項提醒（!）。按箭頭後的改法逐項處理，再跑一遍。")
        elif warn:
            print(f"必備件齊了，有 {warn} 項提醒。接下來做驗證階段的三項測試。")
        else:
            print("必備件齊了。接下來做驗證階段的三項測試。")
        return 1 if bad else 0


def check_common(rep, root, text, fm, body):
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name or not desc:
        rep.add(BAD, "frontmatter", "缺 name 或 description", "檔案開頭用 --- 包住 name 和 description 兩個欄位")
    else:
        n = len(desc)
        if n > DESC_HARD:
            rep.add(BAD, "description", f"{n} 字，超過宿主約 {DESC_HARD} 字的上限，會載入失敗",
                    "壓到 300 字內：一句定位＋明確觸發語＋一句「不在一般性問題上自動觸發」")
        elif n > DESC_SOFT:
            rep.add(WARN, "description", f"{n} 字，建議 {DESC_SOFT} 字內",
                    "刪掉長尾關鍵詞；負責命中的是人名和專屬概念")
        else:
            rep.add(OK, "description", f"{n} 字")
        if not re.search(r"視角|怎麼看|切換到|perspective|what would \S+ think|'s take|channel |in \S+ voice|think like", desc, re.IGNORECASE):
            rep.add(WARN, "觸發語", "description 裡沒有明確的觸發語", "加上「用XX的視角」「XX會怎麼看」這類說法")

    n_lines = text.count("\n") + 1
    if n_lines > LINES_HARD:
        rep.add(BAD, "篇幅", f"SKILL.md {n_lines} 行，超過 {LINES_HARD} 行",
                "把案例詳情移到 references/casebook.md，原話移到 references/voice.md，時間線和譜系移到 references/")
    elif n_lines > LINES_SOFT:
        rep.add(WARN, "篇幅", f"SKILL.md {n_lines} 行，建議 {LINES_SOFT} 行內", "核心檔案每次啟用都載入；只在特定問題上用到的內容下沉到 references/")
    else:
        rep.add(OK, "篇幅", f"SKILL.md {n_lines} 行")

    hits = []
    for f in [root / "SKILL.md", root / "references" / "casebook.md", root / "references" / "voice.md"]:
        if f.exists():
            for i, line in enumerate(f.read_text(encoding="utf-8", errors="replace").split("\n"), 1):
                if ABS_PATH.search(line):
                    hits.append(f"{f.name}:{i}")
    if hits:
        rep.add(BAD, "絕對路徑", "出現本機絕對路徑：" + "、".join(hits[:5]) + ("…" if len(hits) > 5 else ""),
                "改成相對本 Skill 目錄的路徑（references/…）")
    else:
        rep.add(OK, "絕對路徑", "沒有")


def check_sources(rep, secs):
    title, text = find(secs, r"來源|source|reference")
    if text is None:
        rep.add(BAD, "來源", "沒有來源一節", "列出一手來源（他本人寫的、說的、做的）和二手來源")
        return
    primary = secondary = 0
    mode = None
    for line in text.split("\n"):
        if re.match(r"^(#{3,}|\*\*)", line.strip()):
            if re.search(r"一手|primary|first-?hand", line, re.IGNORECASE):
                mode = "p"
            elif re.search(r"二手|secondary|second-?hand", line, re.IGNORECASE):
                mode = "s"
            else:
                mode = None
            continue
        if re.match(r"^\s*(?:[-*+]|\d+[.、)])\s+\S", line):
            if mode == "p":
                primary += 1
            elif mode == "s":
                secondary += 1
    total = primary + secondary
    if total == 0:
        rep.add(WARN, "來源", "來源沒有分成「一手」「二手」兩組，無法統計佔比",
                "用「**一手**」「**二手**」兩個小標題分組，每個來源一行")
    elif primary / total <= 0.5:
        rep.add(BAD, "一手來源佔比", f"{primary}/{total}，沒過半", "補本人著作、訪談原文、決策記錄；二手轉述找到原文再用")
    else:
        rep.add(OK, "一手來源佔比", f"{primary}/{total}")


def check_boundary(rep, secs, v2):
    title, text = find(secs, r"邊界|boundar")
    if text is None:
        rep.add(BAD, "邊界", "沒有邊界一節", "寫清他熟悉的、可以推斷的、沉默與盲區三格，以及這個 Skill 的侷限")
        return
    n = len(list_items(text))
    if n < 3:
        rep.add(BAD, "侷限", f"邊界一節只有 {n} 條清單項", "至少 3 條具體侷限（哪段時間、哪類材料、哪個領域資訊不足）")
    else:
        rep.add(OK, "侷限", f"{n} 條")
    if not re.search(r"調研時間|截至|as of|(cut-?off|researched|distilled|updated|through)[^\n]{0,30}?(19|20)\d\d", text, re.IGNORECASE):
        rep.add(BAD, "調研時間", "沒寫調研時間", "加一行「調研時間：YYYY-MM-DD，之後的變化沒有覆蓋」")
    if not v2:
        return
    grid = [k for k, rx in (("熟悉", r"熟悉"), ("可以推斷", r"推斷"), ("沉默與盲區", r"沉默|盲區")) if not re.search(rx, text)]
    if grid:
        rep.add(BAD, "邊界三格", "缺：" + "、".join(grid), "每一格寫話題和對應的回應方式，執行時才照得著做")
    else:
        rep.add(OK, "邊界三格", "齊")
    decl = [k for k, rx in (("這次蒸餾的盲區", r"盲區"), ("先驗偏向", r"先驗"), ("什麼會推翻結論", r"推翻")) if not re.search(rx, text)]
    if decl:
        rep.add(WARN, "申報", "缺：" + "、".join(decl), "三條申報讓這份蒸餾有保質期")


def check_v2(rep, root, secs, text):
    # 執行紀律
    title, t = find(secs, r"怎麼用|使用說明|角色扮演|執行紀律|how to use")
    if t is None:
        rep.add(BAD, "執行紀律", "沒有「怎麼用我」一節", "按 skill-template.md 保留七條執行紀律")
    else:
        need = {"推斷要說明": r"推斷", "先翻案例": r"案例", "可退出": r"退出", "原話帶出處": r"出處", "點破盲區": r"盲區"}
        miss = [k for k, rx in need.items() if not re.search(rx, t)]
        if miss:
            rep.add(BAD, "執行紀律", "缺：" + "、".join(miss), "七條的意思一條都不能少，措辭可以換成他的口吻")
        else:
            rep.add(OK, "執行紀律", "要點齊")

    # 招式
    title, t = find(secs, r"招式|動手|moves?\b")
    if t is None:
        rep.add(BAD, "招式", "沒有招式一節", "從決策與對話底稿裡挑過去時的敘事句，歸併成 5–8 個可照做的動作")
    else:
        subs = sections(t, 3)
        nosrc = [s for s, b in subs if not has_source(b)]
        if len(subs) < MIN_MOVES:
            rep.add(BAD, "招式", f"{len(subs)} 個，至少 {MIN_MOVES} 個", "檢查底稿裡記了事實、成品裡沒有對應動作的條目")
        elif nosrc:
            rep.add(WARN, "招式", f"{len(subs)} 個，其中沒帶出處的：" + "、".join(nosrc[:4]), "每個招式配一個帶年份和出處的例子")
        else:
            rep.add(OK, "招式", f"{len(subs)} 個，都帶例子")

    # 心智模型
    title, t = find(secs, r"心智模型|看世界|mental model")
    if t is None:
        rep.add(BAD, "心智模型", "沒有心智模型一節", "過三重驗證（跨域復現、有生成力、有排他性）的 3–7 個")
    else:
        subs = sections(t, 3)
        n = len(subs)
        nolimit = [s for s, b in subs if not re.search(r"不靈|失效|侷限|不適用|limit", b, re.IGNORECASE)]
        noevid = [s for s, b in subs if not re.search(r"證據|evidence", b, re.IGNORECASE)]
        if not 3 <= n <= 7:
            rep.add(BAD, "心智模型", f"{n} 個，應為 3–7 個", "太多說明沒篩：只過一兩重驗證的降為啟發式")
        elif nolimit or noevid:
            lack = []
            if noevid:
                lack.append("缺證據：" + "、".join(noevid[:3]))
            if nolimit:
                lack.append("缺失效條件：" + "、".join(nolimit[:3]))
            rep.add(BAD, "心智模型", f"{n} 個；" + "；".join(lack), "每個模型寫證據（兩個不同領域）和什麼時候不靈")
        else:
            rep.add(OK, "心智模型", f"{n} 個，證據與失效條件齊")

    # 常見誤讀
    title, t = find(secs, r"誤讀|以為|misread|misconception")
    if t is None:
        rep.add(BAD, "常見誤讀", "沒有這一節", "從「和先驗不一樣的地方」裡的「推翻」挑至少 2 條")
    else:
        n = max(len(re.findall(r"其實|實際上|in fact", t, re.IGNORECASE)), len(list_items(t)) // 2)
        if n < 2:
            rep.add(BAD, "常見誤讀", f"{n} 條，至少 2 條", "找不到誤讀多半是調研還停在二手轉述裡")
        else:
            rep.add(OK, "常見誤讀", f"{n} 條")

    # 聲音
    title, t = find(secs, r"說話|聲音|表達|voice")
    if t is None:
        rep.add(BAD, "聲音", "沒有聲音一節", "規則加帶出處的原話樣本")
    else:
        blocks = quote_blocks(t)
        sourced = [b for b in blocks if has_source(b)]
        if len(sourced) < 2:
            rep.add(BAD, "原話樣本", f"帶出處的原話段落 {len(sourced)} 段，至少 2 段", "用 > 引用塊放原話，結尾寫「—— 出處」")
        else:
            rep.add(OK, "原話樣本", f"{len(sourced)} 段")

    # 案例
    title, t = find(secs, r"案例|case")
    casebook = root / "references" / "casebook.md"
    if t is None or not casebook.exists():
        rep.add(BAD, "案例庫", "缺案例索引一節或 references/casebook.md", "按 skill-template.md 的格式寫案例卡，並在 SKILL.md 裡建索引")
    else:
        cb = casebook.read_text(encoding="utf-8", errors="replace")
        cards = sections(cb, 2)
        ids = {m.group(1) for s, _ in cards for m in [re.match(r"(C\d+)", s)] if m}
        idx = set(re.findall(r"\bC\d+\b", t))
        nosrc = [s.split("·")[0].strip() for s, b in cards if re.match(r"C\d+", s) and not re.search(r"出處|https?://|《", b)]
        if len(ids) < MIN_CASES:
            rep.add(BAD, "案例庫", f"{len(ids)} 張案例卡，快速檔至少 {MIN_CASES} 張", "標準檔 12 張、深度檔 20 張；失敗和改口的案例至少佔四分之一")
        elif idx - ids:
            rep.add(BAD, "案例索引", "索引裡有、案例庫裡沒有：" + "、".join(sorted(idx - ids)), "索引和 casebook.md 的編號要對得上")
        elif nosrc:
            rep.add(BAD, "案例庫", "沒有出處的案例卡：" + "、".join(nosrc[:6]), "每張卡寫出處和可信度；查不到出處的不收")
        elif ids - idx:
            rep.add(WARN, "案例索引", f"{len(ids)} 張卡，沒進索引的：" + "、".join(sorted(ids - idx)[:6]), "不進索引，執行時就找不到")
        elif len(ids) < STD_CASES:
            rep.add(WARN, "案例庫", f"{len(ids)} 張，夠快速檔；標準檔要 {STD_CASES} 張")
        else:
            rep.add(OK, "案例庫", f"{len(ids)} 張，索引對得上，都有出處")

    if not (root / "references" / "voice.md").exists():
        rep.add(WARN, "原話庫", "沒有 references/voice.md", "8–15 段原話，按場合分組")

    check_derivations(rep, root, secs)

    # 張力
    title, t = find(secs, r"沒想清楚|張力|矛盾|tension")
    if t is None:
        rep.add(BAD, "張力", "沒有這一節", "至少 2 對他身上真實存在的矛盾，兩頭各給證據，不調和")
    else:
        n = len(list_items(t)) or len([p for p in re.split(r"\n\s*\n", t.strip()) if p.strip()])
        if n < 2:
            rep.add(BAD, "張力", f"{n} 對，至少 2 對")
        else:
            rep.add(OK, "張力", f"{n} 處")

    check_boundary(rep, secs, v2=True)
    check_sources(rep, secs)

    # 底稿
    rdir = root / "references" / "research"
    if not rdir.is_dir():
        rep.add(BAD, "調研底稿", "沒有 references/research/", "底稿必須存在產物目錄內，Skill 才是自包含的")
    else:
        if not (rdir / "00-prior.md").exists():
            rep.add(WARN, "先驗快照", "沒有 research/00-prior.md", "沒有它就無從判斷哪些是增量")
        files = [f for f in rdir.glob("0[1-6]-*.md") if f.stat().st_size > 200]
        if len(files) < 3:
            rep.add(BAD, "調研底稿", f"只有 {len(files)} 路底稿", "快速檔至少著作、對話、決策三路")
        else:
            rep.add(OK, "調研底稿", f"{len(files)} 路")
        hold = rdir / "holdout.md"
        if hold.exists():
            urls = set(re.findall(r"https?://[^\s)>\]]+", hold.read_text(encoding="utf-8", errors="replace")))
            leak = []
            for f in (casebook, root / "references" / "derivations.md"):
                if f.exists():
                    body_f = f.read_text(encoding="utf-8", errors="replace")
                    leak += [(f.name, u) for u in urls if u in body_f]
            if leak:
                rep.add(WARN, "封存件", f"封存件的出處也出現在 {leak[0][0]} 裡：" + leak[0][1][:60],
                        "確認那張卡寫的不是封存的那份文件；是的話換一件封存件或刪掉那張卡")
            else:
                rep.add(OK, "封存件", f"有，{len(re.findall(r'^## H', hold.read_text(encoding='utf-8', errors='replace'), re.MULTILINE))} 件")
        elif re.search(r"未做增量測試", text):
            rep.add(WARN, "封存件", "沒有封存件，已在 Skill 裡寫明未做增量測試")
        else:
            rep.add(BAD, "封存件", "沒有 research/holdout.md，也沒寫明未做增量測試",
                    "提煉前挑 3–5 件一手材料封存；來源不足 10 條時在邊界裡寫「未做增量測試」")


STEP = re.compile(r"^\s*\d+[.、)]\s+\S.*$", re.MULTILINE)
STEP_LABEL = re.compile(r"〔(原文|轉述|推斷)〕")


def check_derivations(rep, root, secs):
    """推導鏈卡：references/derivations.md 與 SKILL.md 的推導鏈索引。"""
    deriv = root / "references" / "derivations.md"
    title, t = find(secs, r"推導")
    if not deriv.exists():
        if t is not None:
            rep.add(BAD, "推導鏈卡", "SKILL.md 有推導鏈索引，但沒有 references/derivations.md",
                    "照 reverse-derivation-playbook.md 第 3 節的格式寫推導鏈卡")
        else:
            rep.add(WARN, "推導鏈卡", "沒有 references/derivations.md",
                    f"挑他有完整論證的文件，照 reverse-derivation-playbook.md 拆 {MIN_DERIV}–{STD_DERIV} 張推導鏈卡")
        return

    cards = [(s, b) for s, b in sections(deriv.read_text(encoding="utf-8", errors="replace"), 2)
             if re.match(r"D\d+", s)]
    ids = {re.match(r"(D\d+)", s).group(1) for s, _ in cards}
    if len(ids) < MIN_DERIV:
        rep.add(BAD, "推導鏈卡", f"{len(ids)} 張，至少 {MIN_DERIV} 張",
                f"快速檔 {MIN_DERIV} 張、標準檔 {STD_DERIV} 張；結論後來錯了的文件至少佔四分之一")
        return

    lack, unlabeled, heavy, isolated = [], [], [], []
    for s, b in cards:
        cid = re.match(r"(D\d+)", s).group(1)
        miss = []
        if not re.search(r"結論", b):
            miss.append("結論")
        if not re.search(r"出處|https?://|《[^》]+》", b):
            miss.append("出處")
        if not re.search(r"排除|替代", b):
            miss.append("排除的替代方案")
        steps = STEP.findall(b)
        if len(steps) < 2:
            miss.append(f"推導鏈只有 {len(steps)} 步")
        if miss:
            lack.append(f"{cid}（{'、'.join(miss)}）")
        no_label = [x for x in steps if not STEP_LABEL.search(x)]
        if no_label:
            unlabeled.append(f"{cid} 有 {len(no_label)} 步")
        labels = [m.group(1) for x in steps for m in [STEP_LABEL.search(x)] if m]
        if labels and labels.count("推斷") / len(labels) > 0.5 and "推斷為主" not in b:
            heavy.append(cid)
        if not (set(re.findall(r"\b[CD]\d+\b", b)) - {cid}):
            isolated.append(cid)

    if lack:
        rep.add(BAD, "推導鏈卡", "缺必備欄位：" + "；".join(lack[:5]),
                "每張卡要有文件出處、結論、至少 2 步推導鏈和排除的替代方案")
    elif unlabeled:
        rep.add(BAD, "推導鏈標記", "沒標〔原文〕〔轉述〕〔推斷〕的步驟：" + "、".join(unlabeled[:5]),
                "每一步都標一個；推斷寫成原文，使用者會當成他就是這樣想的")
    elif len(ids) < STD_DERIV:
        rep.add(WARN, "推導鏈卡", f"{len(ids)} 張，夠快速檔；標準檔要 {STD_DERIV} 張")
    else:
        rep.add(OK, "推導鏈卡", f"{len(ids)} 張，欄位與標記齊")
    if heavy:
        rep.add(WARN, "推導鏈推斷比例", "推斷超過一半的卡：" + "、".join(heavy[:5]),
                "換一份論證完整的文件；換不到就在卡末註明「推斷為主」")
    if len(isolated) == len(cards):
        rep.add(WARN, "推導鏈歸納", "沒有一張卡在「反覆出現」連到其他推導鏈卡或案例卡",
                "跨文件比對：同一種走法出現在兩張以上的卡，才是招式或心智模型的證據")

    if t is None:
        rep.add(BAD, "推導鏈索引", "SKILL.md 沒有推導鏈索引", "按 skill-template.md 建索引，執行時才找得到")
        return
    idx = set(re.findall(r"\bD\d+\b", t))
    if idx - ids:
        rep.add(BAD, "推導鏈索引", "索引裡有、derivations.md 裡沒有：" + "、".join(sorted(idx - ids)),
                "索引和 derivations.md 的編號要對得上")
    elif ids - idx:
        rep.add(WARN, "推導鏈索引", "沒進索引的卡：" + "、".join(sorted(ids - idx)[:6]), "不進索引，執行時就找不到")
    else:
        rep.add(OK, "推導鏈索引", "對得上")


def check_v1(rep, secs, text):
    title, t = find(secs, r"心智模型|mental model")
    n = len(sections(t, 3)) if t else 0
    if not 3 <= n <= 7:
        rep.add(BAD, "心智模型", f"{n} 個，應為 3–7 個")
    else:
        rep.add(OK, "心智模型", f"{n} 個")
    if t and not re.search(r"侷限|失效|不適用|盲區|limit", t, re.IGNORECASE):
        rep.add(BAD, "模型侷限", "心智模型沒有寫失效條件")
    title, t = find(secs, r"表達|說話|voice|expression")
    if t is None:
        rep.add(BAD, "表達", "沒有表達一節")
    else:
        rep.add(OK, "表達", "有")
    title, t = find(secs, r"張力|矛盾|沒想清楚|價值觀|tension")
    if t is None or not re.search(r"張力|矛盾|tension|paradox", t, re.IGNORECASE):
        rep.add(BAD, "內在張力", "沒找到張力或矛盾的記錄")
    else:
        rep.add(OK, "內在張力", "有")
    check_boundary(rep, secs, v2=False)
    check_sources(rep, secs)


def main():
    if len(sys.argv) < 2:
        print(__doc__.strip())
        sys.exit(2)
    p = Path(sys.argv[1])
    root = p if p.is_dir() else p.parent
    skill = root / "SKILL.md"
    if not skill.exists():
        print(f"✗ 找不到 {skill}。引數應是人物 Skill 的目錄，或其中的 SKILL.md。")
        sys.exit(2)

    text = skill.read_text(encoding="utf-8", errors="replace")
    fm, body = split_frontmatter(text)
    secs = sections(body, 2)
    v2 = (root / "references" / "casebook.md").exists() or find(secs, r"招式|動手")[1] is not None

    rep = Report()
    print(f"機檢：{root.name}（{'新骨架' if v2 else '舊版骨架'}）")
    print("-" * 56)
    check_common(rep, root, text, fm, body)
    if v2:
        check_v2(rep, root, secs, text)
    else:
        check_v1(rep, secs, text)
    code = rep.dump()
    if not v2:
        print("這是沒有招式、案例庫和常見誤讀的舊版 Skill。底稿還在的話，可以讓女媧「升級」它，不用重新調研。")
    sys.exit(code)


if __name__ == "__main__":
    main()
