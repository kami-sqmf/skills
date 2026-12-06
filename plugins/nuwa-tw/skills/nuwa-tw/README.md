<p align="center">
<img src="assets/icon.svg" width="96" alt="nuwa-tw">
</p>

# 女媧（台灣版）

把一個人或一個主題的思考方式蒸餾成可執行的 Skill：先寫下既有認識，再調研一手材料、提煉招式與心智模型、整理案例與原話，最後用封存題和兩組對照驗證它是否真的帶來增量。

本專案改寫自 [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill) v2.0.2，全文改為台灣繁體中文與台灣用語，中文來源改以台灣媒體為主。

## 安裝

從 kami 市集安裝，和 `kami` 外掛各自獨立：

```
claude plugin marketplace add kami-sqmf/skills
claude plugin install nuwa-tw@kami
```

移除：`claude plugin uninstall nuwa-tw@kami`。

不用外掛時，也可以把整個資料夾放到 `~/.claude/skills/nuwa-tw/`。

## 目錄

| 路徑 | 內容 |
|---|---|
| `SKILL.md` | 主流程：定題、先驗快照、採集與封存、提煉、成形、驗證 |
| `references/` | 各階段的操作手冊 |
| `scripts/` | 調研摘要、品質檢查、字幕轉換腳本 |
| `examples/` | 費曼、芒格、Paul Graham 三個人物範例，加上商業分析團隊（商周、胡采蘋節目）一個主題範例 |

## 授權

MIT。原作版權屬於 Huashu（花叔），見 `LICENSE`。
