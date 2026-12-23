---
name: to-questionnaire
description: "Turn a decision the user cannot settle alone into a Markdown questionnaire for one other person to fill in, async or in a meeting. Interview the user only about the send (who it goes to, and what they need back), then write questions aimed at the gap between what the recipient knows and what the user needs. Use for /to-questionnaire, turn this into a questionnaire, write questions for someone else, or when the facts sit with a person the user cannot quiz in this chat."
disable-model-invocation: true
license: MIT
metadata:
  adapted-from: "skills/productivity/to-questionnaire in mattpocock/skills (https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/to-questionnaire). Thanks to Matt Pocock for the original."
  upstream-commit: "6634aff3416b6cd9cc6ac825ab68349096ff35eb"
  upstream-license: "MIT, Copyright (c) 2026 Matt Pocock, https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/LICENSE"
---

# To questionnaire

Turn something the user cannot answer alone into a **questionnaire**: a Markdown document they hand to one person to fill in async, or fill out together in a meeting. The recipient holds knowledge the user lacks. The questionnaire pulls it out of them.

This is not `grill-me`, which interviews the user about a plan they can decide. It is not `research`, which looks answers up in primary sources. It is not `handoff`, which writes a brief for another agent.

**Grill the send, not the subject.** Interview the user only about the send, which they can always answer: who it goes to, and what they need back. The questions in the document then target the **gap** between what the recipient knows and what the user needs.

Look up anything you can find yourself (files, history, docs) instead of asking the user for it. Do not invent recipient details the user has not given.

## 1. Who is it going to?

Ask, in one exchange, the recipient's role, expertise, and relationship to the user. This fixes the questionnaire's tone and how much context it must carry. Done when you know who the recipient is and what they know that the user does not.

## 2. What do you need back?

Ask, in one exchange, the specific decisions or facts the user cannot resolve alone and needs from this person. Done when you have a concrete list of what the user must walk away able to do or decide.

## 3. Write the questionnaire

Draft questions aimed at the gap from steps 1 and 2, following the document structure below.

Write the file outside the workspace, in the operating system's temporary directory (`$TMPDIR`, else `/tmp`, or `%TEMP%` on Windows), as `to-questionnaire-<slug>.md`, with the slug taken from the topic. If that file already exists, pick a new name. Never write it into the repo. Report the absolute path. Done when the file exists and every item the user named in step 2 is covered by a question.

Leave out secrets, credentials and personal data the recipient does not need in order to answer.

## Document structure

Frame the document as a **discovery questionnaire**: the user lacks context, the recipient holds it. Order questions most-important-first, since async means you may only get one pass, and group them under `##` headings by theme once there are more than a handful. Write it using the template below.

```markdown
# <Questionnaire title>

**Purpose:** why this questionnaire exists and the decision riding on it.

**From:** <the user>, **To:** <the recipient>, **How your answers will be used:** <where they go>

## Context

One paragraph orienting a recipient who was not in the user's head. Enough to answer well, not a page.

## How to answer

Deadline and rough effort. Partial answers and "I don't know" are useful: flag anything you are unsure of rather than skipping it.

## <Theme heading>

One `##` section per theme. Under each, its questions, most-important-first. Every question is one idea, never compound, with an answer stub directly beneath, and a one-line *why this matters* only where the question could be misread or invite a throwaway answer.

### What load is the system expected to handle at launch?

*Why this matters: it decides whether we provision for burst traffic now or defer it.*

>

## Anything else?

A closing catch-all: anything we did not ask that we should know?
```

## Reply

- The absolute path of the questionnaire.
- Who it is for, and the decisions or facts it is meant to bring back.
- Anything from step 2 that is still open or unclear.
