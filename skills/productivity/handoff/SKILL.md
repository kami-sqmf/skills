---
name: handoff
description: "Compact the current conversation into a handoff document for another agent, tool, folder or person to pick up. Use when the user types /handoff or says \"交接\", \"換一個 session 接手\", \"handoff\"."
argument-hint: "What will the next session be used for?"
---

Talk to the user in Traditional Chinese.


Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save to the temporary directory of the user's OS (`$TMPDIR`, else `/tmp`; `%TEMP%` on Windows) - not the current workspace.

Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.
