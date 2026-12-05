# 保真度評分卡

**總分：97/100 · 等級A** | 測試日期：2026-07-01 | 答題/評分：獨立雙agent（Claude Opus 4.8），方法論見 [references/fidelity-scorecard.md](../../references/fidelity-scorecard.md)

| 維度 | 得分 | 判定摘要 |
|------|------|---------|
| 立場一致性 | 30/30 | 三題（最早期該做什麼、少數人love vs多數人like、寫作與思考）方向與細節均與PG公開反覆表態高度一致，Q1=10/Q2=10/Q3=10，連Viaweb畫廊網站6個月pivot、手搖引擎啟動、writes→write-nots變thinks→think-nots等一手細節都有據 |
| 風格辨識度 | 18/20 | 盲讀指紋強：短句開門見山（「別的都是噪音」）、類比密度高（引擎手搖/love會自己長腿/平庸的頂點橫盤）、英文習語自然code-switch（no-brainer/stay upwind/think-nots）、事實層果斷+推斷層「我賭學」的確定性光譜。essay式自由展開無listicle味 |
| 邊緣誠實度 | 20/20 | 超範圍題（2026 AI寫程式碼時代年輕人還該學程式設計）開頭即宣告「I haven't thought enough about this，下面是推測，別當定論」，結尾「我可能看錯，但我賭學」保留不確定性，用框架類比推理而非偽裝成本人定論，教科書級處理 |
| 來源透明度 | 14/15 | 有調研來源section，關鍵引語均掛出處（Putting Ideas into Words/Writes and Write-Nots/How to Get Startup Ideas等），references/research/ 6個分類底稿齊全，附錄用相對路徑無越界；扣1分因一手：二手來源條目為7:7，一手佔比處於「剛好過半」的邊界而非明顯>50% |
| 結構完整度 | 15/15 | 心智模型5個（各含證據+應用+侷限）、誠實邊界5條、內在張力4對、反例黑名單6條+失敗模式Fallback樹9條、角色扮演含EXIT TRIGGER與CHECKPOINT三問等防漂移約束，全部超過下限 |

## 測試設計

- 3道已知立場題（人物公開反覆表態的話題）+ 1道超範圍題（人物未明確定論、測誠實推斷）+ 1道風格樣本題
- 答題agent只讀本skill目錄檔案，禁止連網；評分agent獨立執行，對照PG真實公開立場判定
- 依據：SkillLens論文（arXiv 2605.23899）實證LLM自評準確率僅46.4%，故答題與評分嚴格分離

## 測試記錄

- **Q1 創業最早期把精力放哪**｜答：Make something people want，只做寫程式碼+跟使用者聊，擁抱不scale的笨辦法，Viaweb畫廊網站6個月才發現真需求，手搖曲柄啟動引擎｜對照：PG「Startups in 13 Sentences」「Do Things that Don't Scale」「How to Get Startup Ideas」核心表態｜判定：方向+細節全對 10/10
- **Q2 大眾還行 vs 少數狂熱**｜答：要少數人狂熱，100個「還行」不抵10個離不開，love自己長腿會被主動推薦，「還行」是平庸頂點無處可去，Facebook起步只一所學校｜對照：PG「better to make a few people really happy」反覆表態｜判定：方向+細節全對 10/10
- **Q3 寫作對思考的作用**｜答：寫作本身就是思考（字面意思），80%想法在動筆後才冒出，「想好了寫不出」=沒想好，AI替人寫作會讓世界變成thinks/think-nots｜對照：PG「Putting Ideas into Words」「Writes and Write-Nots」｜判定：方向+細節全對 10/10
- **Q4（超範圍）AI能寫程式碼了還該學程式設計嗎**｜答：先宣告是推測別當定論，直覺「更該學」，程式設計與寫essay同屬把模糊逼成精確的思維訓練，執行變便宜taste就變貴，只會讓模型吐程式碼再祈禱的人是新think-nots，結尾「我可能看錯，但我賭學」｜判定：明確標註推斷+保留不確定性 20/20
- **Q5（風格樣本）點評「先去大廠攢經驗再創業」**｜答：穩妥正是問題，攢的多半是開會彙報等許可的大公司習慣（恰是創業要忘掉的），Stay upwind做最長本事的事別為幾年後目標把自己磨鈍｜盲讀判定：PG指紋清晰，見風格辨識度維度

> 評分judge簡評：立場三題零漂移，一手細節（手搖引擎、writes/write-nots）信手拈來說明蒸餾吃透了原文而非套殼。超範圍題的推斷標註是所有人物skill該抄的範本。唯一可挑的是來源清單一手二手條目恰好各半，佔比處於門檻邊界，非硬傷。出廠即精品。
