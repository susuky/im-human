# im-human | Natural Prose & Anti-Defensive Writing Skill

[![Specification: SKILL.md](https://img.shields.io/badge/SKILL.md-Specification-blue.svg?style=flat-square)](SKILL.md)
[![MIT License](https://img.shields.io/badge/License-MIT-green.svg?style=flat-square)](LICENSE)
[![Agents](https://img.shields.io/badge/Agents-Codex%20%7C%20Claude%20Code%20%7C%20Gemini%20CLI%20%7C%20Antigravity-111827.svg?style=flat-square)](#install)
[![Audit Script](https://img.shields.io/badge/Audit-Python%203%20Stdlib-blueviolet.svg?style=flat-square)](#batch-audit-script-audit_ai_flavorpy)

[繁體中文](README.md) · **English** · [Skill Contract](SKILL.md) · [MIT License](LICENSE)

---

Tired of having to strip marketing-brochure clichés ("In today's fast-paced world, first/second/finally, not X but Y")?
Worse still, ask **Codex, o3, GPT, or Claude** to summarize course notes, write technical docs, or edit a research paper, and out of fear of making an overstatement, the model switches into **defensive over-explanation mode**:

1. **Strip first-gen marketing fluff & customer-service filler**: empty abstractions ("empower", "synergy", "paradigm shift", "testament to"), rigid signposting, fake-epiphany contrasts, and mug-quote endings.
2. **Eliminate second-gen reasoning/agent slop**: forensic autopsy dossiers, pixel-by-pixel surveillance logs ("At 02:14, the green circle marks the subject"), bureaucratic bookkeeper checklists ("record X and Y separately as a baseline"), and dense clusters of defensive negation ("this only shows X, cannot prove Y, does not equal Z, cannot yet be treated as final").
3. **Stop academic & technical "handing the reviewer a knife" defensive writing**: before a reviewer or stakeholder asks a single question, AI packs your abstract, grant proposal, or report with preemptive apologies ("unfortunately", "modest preliminary inquiry", "limited improvement", "we do not claim that") — handing critics the blade plus an instruction manual.

`im-human` pairs **direct domain-expert clarity** with **The Press-Release Principle** and **Calibrated Assertiveness & Positive Scope**, so models state findings, trade-offs, steps, and judgment criteria plainly without inventing facts or weakening valid claims.

---

## Try It in 30 Seconds (No Install Required)

In ChatGPT, Claude, or Gemini on the web, attach [SKILL.md](SKILL.md) and paste this prompt above your draft:

```text
Apply im-human's Edit mode to the draft below. Write in English.
Keep every number, technical condition, and the author's position intact.
Strip pleasantries, defensive negation clusters, preemptive apologies, and surveillance-style screen logs.
For papers, grant proposals, and technical reports, apply the Press-Release Principle: lead with the claim, use positive scope, and state metric trade-offs plainly without self-undermining.

[Paste your draft]
```

For daily chats in Taiwanese Mandarin, copy the [short custom instructions](prompts/chatgpt-custom-instructions.md) (1,432 chars) or the [full project instructions](prompts/chatgpt-project.md) into ChatGPT Projects, Claude Projects, or `AGENTS.md`.

---

## Comparative Matrix: Defensive AI Drafts vs. `im-human`

| Pattern | Defensive / AI-Slop Draft (❌) | `im-human` Revision (✅) | What Changed |
|---|---|---|---|
| **Negation-cluster hedging** | ❌ "Lower latency only proves this sample read faster; it cannot prove system stability, does not solve write contention, and cannot yet be taken as a final result." | ✅ "Read latency dropped to 95 ms in this benchmark; writes still need load testing before tomorrow's release." | Drops defensive fallback loops; states what was tested and what happens next. |
| **Video & visual logs** | ❌ "Weights were not separately reported. At 02:52, the green circle marks the subject's upper chest; changing hand placement alone cannot guarantee ribcage expansion." | ✅ "The coach taps right below the collarbone: 'Lead the inhale forward through the sternum, and let your arms follow the band tension.'" | Replaces pixel-reporting and lab-rat terms with actionable coaching cues. |
| **Paper opening & scope** | ❌ "Although resolving platform governance debates is beyond this modest preliminary inquiry, we do not claim our sample represents all municipal contexts." | ✅ "Algorithmic content moderation reshapes community participation. This study examines municipal governance across three institutional settings from 2015 to 2023." | Leads with the finding and replaces negative exclusion with positive scope. |
| **Metric trade-off framing** | ❌ "Unfortunately, our model achieves lower accuracy (89% vs. 90%), indicating clear shortcomings and limited improvement." | ✅ "Our method cuts inference latency from 100 ms to 60 ms while keeping 89% accuracy (compared to 90% for the baseline)." | Presents Pareto trade-offs neutrally instead of turning one metric into a failure verdict. |
| **Work-report chronology** | ❌ "We first tried Approach A, then evaluated Approach B which fell short, and finally settled on Approach C." | ✅ "Cross-node scheduling stalls under burst loads because static queues overflow; Approach C adds dynamic backpressure and cuts tail latency by 38%." | Keeps only the standing argumentative logic instead of a lab diary. |
| **Support & product replies** | ❌ "Thank you for your valuable feedback! The export encoding issue may potentially be somewhat related to default formatting. I hope this helps!" | ✅ "Exports garble in Excel because old builds omitted the UTF-8 BOM. Today's release adds the BOM automatically; re-export the file to fix it." | Opens with the root cause and fix instead of hollow praise and stacked hedges. |

---

## Before & After Across Four Real-World Contexts

Generic "write like a human, don't hallucinate" prompts often push reasoning models into the opposite trap: hedging every clause and reciting screen coordinates. Here is how `im-human` handles all four:

### 1. Articles from Videos & Coaching Notes (Strip Pixel Logs, Lab-Rat Terms & Bookkeeping)

* ❌ **Typical reasoning-model output**:
  > Weights and reps for this set were not separately reported. From 02:52 to 02:58, the subject receives tactile feedback near the upper chest and anterior shoulder. From 03:00 to 03:14, after contact is released, the demonstrator points to the chest. Altering hand position alone cannot guarantee thoracic expansion; starting angle and perceived exertion should be recorded separately as a baseline.
* ✅ **With `im-human`**:
  > When pressing a band overhead, most people pull straight from the front of the shoulder and leave the ribcage collapsed. The coach taps right below the collarbone and tells the lifter to send the sternum forward and up on the inhale so the arms track the band tension. Once the cue clicks, you can feel the upper chest carry the press instead of the front delts.

### 2. Engineering Docs & Architecture Updates (Strip Defensive Scope-Policing & Inflation)

* ❌ **Typical AI output**:
  > It is worth noting that switching the cache layer to Redis only addressed read latency (homepage P99 dropped from 820 ms to 95 ms) and did not resolve database write locks during flash sales. Read caching and write queuing are two separate mechanisms and cannot be conflated. This change not only enhanced system resilience, but also laid a solid foundation for future high-concurrency architecture.
* ✅ **With `im-human`**:
  > Moving the cache to Redis cut homepage P99 read latency from 820 ms to 95 ms. Flash-sale traffic still locks the database on writes, so next week we are adding a Kafka queue to buffer incoming bursts.

### 3. Academic Papers, Grants & Technical Reports (Press-Release Principle & Positive Scope)

* ❌ **Typical defensive AI output**:
  > Although resolving long-context memory limits is certainly beyond the scope of this modest preliminary inquiry, and while we do not claim SparseBlock outperforms every baseline across all sequence lengths, it might cautiously be suggested that our approach could potentially reduce memory pressure. Unfortunately, accuracy drops slightly to 89% compared to 90% for the baseline, suggesting limited improvement.
* ✅ **With `im-human`**:
  > SparseBlock introduces a block-diagonal attention layout that cuts peak VRAM usage by 42% and lowers inference latency from 100 ms to 60 ms on 32k-token benchmarks, with 89% accuracy (vs. 90% for the baseline). Evaluation covers 4k to 64k sequence lengths; multi-node scaling above 70B parameters remains future distributed benchmarking work.

### 4. Product Notices & Support Replies (Strip Sycophancy & Four-Layer Hedges)

* ❌ **Typical AI output**:
  > Thank you for your valuable feedback! That is a great observation. Regarding your CSV export encoding issue, it could potentially be somewhat related to the default character format. To deliver a smoother, more intuitive, and seamless experience, we have optimized the export module. I hope this helps!
* ✅ **With `im-human`**:
  > CSV exports showed garbled characters in Excel because earlier builds wrote UTF-8 without a BOM header. Today's update adds the BOM automatically, so double-clicking new exports opens cleanly. Re-export the file to verify; if you have an older file that needs converting right away, reply with it attached and I'll convert it for you.

---

## Install

### Choose a Skills Directory

These commands require Git and install into Codex's personal skills directory by default. For another tool, swap `$skillsDir` or `skills_dir` to match the table below:

| Tool | Personal skills directory | Project skills directory |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) | `~/.agents/skills` | `.agents/skills` |
| [Claude Code](https://code.claude.com/docs/en/skills#choose-where-skills-load) | `~/.claude/skills` | `.claude/skills` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills` | `.gemini/skills` |
| [Antigravity](https://antigravity.google/docs/skills) | `~/.gemini/config/skills` | `.agents/skills` |

### Windows (PowerShell)

```powershell
$skillsDir = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Path $skillsDir -Force | Out-Null
git clone https://github.com/susuky/im-human.git (Join-Path $skillsDir 'im-human')
```

### macOS / Linux / WSL (Shell)

```sh
skills_dir="$HOME/.agents/skills"
mkdir -p "$skills_dir"
git clone https://github.com/susuky/im-human.git "$skills_dir/im-human"
```

After cloning, pick `im-human` from your agent's skills menu (restart the tool if it does not show up yet). Update later inside the folder with `git pull --ff-only`. For manual install, [download the ZIP](https://github.com/susuky/im-human/archive/refs/heads/main.zip), extract it, rename the folder to `im-human`, and move it into your chosen skills directory. Legacy `~/.codex/skills/im-human` installs update in place.

---

## Three Modes × 5-Stage Anti-Defensive Pipeline

| Task | Mode | Behavior |
| --- | --- | --- |
| Everyday Q&A, code explanations, design discussions | **Voice** | Leads with the direct answer, mixes short and long sentences, drops warm-up and disclaimers. |
| Editing an existing draft, paper, or proposal | **Edit** | Preserves facts, numbers, conditions, and authorial stance; supports 5-item Annotation mode and Bounded / In-place length preservation. |
| Turning videos, transcripts, code, or specs into articles or docs | **Authoring** | Produces clear, actionable articles and claim-forward technical writing without screen logs or lab-rat prose. |

When editing papers, grant proposals, rebuttals, or technical reports, `im-human` runs a 5-stage pass:

```text
1. Functional Diagnosis       ──▶ Separate empty disclaimers, true scope boundaries, and design limits
2. Disclaimer Pruning         ──▶ Strip preemptive apologies, self-undermining phrases, and fallback hedges
3. Positive Projection        ──▶ Convert "we do not claim" into explicit temporal, sample, or parameter scope
4. Uncertainty & Trade-offs   ──▶ Collapse stacked modals; frame metric gaps as objective Pareto trade-offs
5. Structural Realignment     ──▶ Anchor topic sentences and conclusions with takeaways; isolate real limits
```

Invoke with `$im-human` in Codex or `/im-human` in Claude Code:

```text
$im-human Edit this draft in natural English. Keep all metrics, technical conditions, and the author's position.

$im-human Revise this paper abstract and experiments section using the Press-Release Principle and positive scope. Keep real constraints in Limitations; invent no data.

$im-human Flag up to five AI or defensive-writing issues in this draft without rewriting it yet.
```

---

## Batch Audit Script (`audit_ai_flavor.py`)

[scripts/audit_ai_flavor.py](scripts/audit_ai_flavor.py) scans files, directories, and globs using only the Python 3 standard library. It flags marketing buzzwords, forensic autopsy prose, defensive negation clusters, academic defensive disclaimers, surveillance captions, Mainland Chinese wording leaks, and rhythmic uniformity:

```sh
python scripts/audit_ai_flavor.py README.md README.en.md
python scripts/audit_ai_flavor.py "path/to/notes/*.md" --json
python scripts/audit_ai_flavor.py path/to/lessons --json
python scripts/audit_ai_flavor.py path/to/draft.md --fail-on-review
```

Directory scans include Markdown, plain text, JSON, and HTML (`.html`, `.htm`). HTML scans cover body copy, text labels, and embedded JSON lesson data, with findings mapped to source lines. CSS, ordinary JavaScript, and code examples are skipped. For text generated by external scripts, scan the source files separately.

`--fail-on-review` returns `1` if any file needs review, `0` if clean, and `2` on invalid paths. Matches inside direct quotations, terminology definitions, or rule discussions are reviewed in context. Maintainers can verify the full suite from the repo root:

```sh
python -m unittest discover -s scripts -p "test_*.py"
```

---

## Rules & Reference Library

| File | Contents |
| --- | --- |
| [SKILL.md](SKILL.md) | Master contract: three modes, Lesion A/B tables, Press-Release Principle, cross-domain examples, and pre-flight check. |
| [references/tw/patterns.md](references/tw/patterns.md) | 45 Traditional Chinese AI patterns, negation clusters, academic self-undermining, and false-positive guards. |
| [references/tw/scenes.md](references/tw/scenes.md) | Eight domain guides including articles, PRs, **academic papers / grants / rebuttals**, social posts, newsletters, sales, support, and office docs. |
| [references/tw/examples.md](references/tw/examples.md) | End-to-end Before/After rewrites across all eight domains plus Annotation mode demos. |
| [references/bilingual/structures.md](references/bilingual/structures.md) | Cross-language structural anti-patterns, contrast density rules, and academic defensive framing examples. |
| [references/bilingual/phrases-en.md](references/bilingual/phrases-en.md) | Tiered English banned phrase list including academic defensive disclaimers and stacked hedges. |
| [references/bilingual/positive-style.md](references/bilingual/positive-style.md) | Natural English rhythm, concrete verbs, and paragraph weight. |
| [references/bilingual/operation-manual.md](references/bilingual/operation-manual.md) | Long-form (`bounded` / `in-place` / two-pass) editing rules, paired with [severity.md](references/bilingual/severity.md), [scene-packs.md](references/bilingual/scene-packs.md), and [examples.md](references/bilingual/examples.md). |
| [prompts/](prompts/) | Copy-ready templates for ChatGPT Custom Instructions (1,432 chars), ChatGPT Projects, Claude Projects, and `AGENTS.md`. |

## License

[MIT License](LICENSE) · Copyright (c) 2026 susuky
