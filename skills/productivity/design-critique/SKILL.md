---
name: design-critique
description: Structured design critique of a web page, HTML file, app or site screenshot, slide deck, poster or Canva design, covering first impression, usability, visual hierarchy, consistency and accessibility, then a question card to pick which fixes to make. Use when the user says "審設計", "看一下這個設計", "這個畫面怎麼樣", "幫我挑毛病", "版面哪裡怪", "設計回饋", "review this design", "critique this", or shares a screenshot, HTML page, deck or Canva link and asks for feedback.
---

# Design critique

Talk to the user in Traditional Chinese, following `chinese-documentation`.

This skill sets three things the user wants every time: the report covers five dimensions, it's in Chinese, and it ends with a question card to pick fixes. Everything else here is a reminder, not a rule. Use your own design judgment: lead with what matters most for this design, go deeper where the real problems are, skip checks that don't apply, and raise things the lists below don't mention.

The design stays untouched until the user picks fixes on the card.

## Look at the real thing

Get as close to what the end user sees as the tools allow. For an HTML page that usually means reading the source and also rendering it (desktop and mobile widths), so you can judge both the look and what only the code shows, such as real colour values, focus styles and `alt` text. For a screenshot, read the image. For slides, posters or Canva, view each page the way it will be seen (projected, printed, on a phone). Say where a finding came from when it matters: measured from code, or estimated from an image.

Infer context (what it is, who it's for, how finished it is) from the design and the conversation, and state your inference in one line at the top. Ask only when the answer would change the verdict.

## Five dimensions

Cover each; how much you write under each is your call.

1. **第一印象**：what the eye lands on first, whether the purpose is clear at a glance, whether the feel fits the audience.
2. **可用性**：can the main task be done easily; are actions and states obvious; anything unnecessary in the way.
3. **視覺層級**：reading order, emphasis, grouping through whitespace and alignment.
4. **一致性**：spacing, colour, type, components; with the project's design system if there is one.
5. **無障礙**：contrast, target sizes, readability, not relying on colour alone.

Things easy to overlook in this user's work, worth a glance when relevant: responsive behaviour and empty, loading or error states in HTML pages; text density and legibility at distance in slides and posters; Chinese typography (full-width punctuation, spacing between Chinese and Latin, CJK fonts without faux bold or italic, comfortable line height). WCAG AA (4.5:1 body text, 3:1 large text) is a useful yardstick for contrast.

## The report

Good findings are specific (which element, where), say why it matters, and propose a concrete fix, with values when you can. Number findings across the report (#1, #2, …) so the card can point at them, and mark severity:

- 🔴 **嚴重**：擋住主要任務、看不懂重點，或不符合無障礙最低標準。
- 🟡 **中等**：造成猶豫、誤讀或明顯不一致。
- 🟢 **輕微**：打磨層級的細節。

A shape that usually works (adapt freely: tables or prose, merge or reorder sections, add a before/after sketch when it helps):

```markdown
## 設計審查：[設計名稱]

> 推定情境：[是什麼、給誰、哪個階段]

### 總評
[一到兩句：最好的地方與最大的改善機會]

### 1. 第一印象
### 2. 可用性
### 3. 視覺層級
### 4. 一致性
### 5. 無障礙
（每一面向列出編號、問題、嚴重度、建議改法；沒問題就一句話帶過）

### 做得好的地方

### 優先修正
1. **#[編號] [修正]**：[為什麼、怎麼改]
```

## Card, then fix

End with a question card (`AskUserQuestion`, `multiSelect: true`) asking which fixes to make: options labelled with finding number and severity, most important first, related small ones bundled when there are more than fit. Then stop and wait.

After the user picks: if you can edit the source (an HTML file, project code, a Canva design through its connector), make the picked fixes and show before and after. If you can't, turn the picked findings into a spec someone can apply. Mention anything outside the design you noticed in one line; don't fix it unasked.
