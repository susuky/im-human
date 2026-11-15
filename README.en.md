# im-human | Anti-defensive writing and natural prose

Help Codex, Claude, and other AI assistants drop defensive explanations and write clear answers, lessons, and technical documentation. Supports Traditional Chinese as used in Taiwan and English.

Use it when answers open with disclaimers, video notes read like timestamp logs, or customer-service pleasantries bury the fix. Edits preserve the draft's facts, numbers, conditions, and position. Lessons explain principles, actions, and what to look for.

[繁體中文](README.md) · [Skill rules](SKILL.md) · [MIT License](LICENSE)

## Try it on a paragraph

In a web chat, attach [SKILL.md](SKILL.md), then paste this request and your draft:

```text
Apply im-human's Edit mode to the text below. Write in English.
Preserve the facts, numbers, conditions, and author's position.
Remove pleasantries and explanations added to fend off imagined objections.

[Paste your draft]
```

For everyday conversations in Taiwanese Mandarin, paste the code block from the [short custom instructions](prompts/chatgpt-custom-instructions.md) into your custom-instructions field. The [full project instructions](prompts/chatgpt-project.md) also cover lessons and documentation. Both instruction templates request Traditional Chinese output.

## Before and after

These are hand-written, fictional examples. Each original draft includes the facts, actions, and commitments used in its revision.

### Everyday answers: keep the useful practice

**Before**

> In today's increasingly remote workplace, asynchronous communication has become an indispensable team capability. Our team requires anything that can be explained in three paragraphs to go into Notion instead of a meeting, with replies due within 24 hours. First, this helps establish clear documentation practices; second, it reduces synchronous meetings; finally, after two months, weekly meeting time fell by half. At the end of the day, remote work is a journey of discipline and trust.

**After**

> Our team puts anything we can explain in three paragraphs into Notion, with replies due within 24 hours, saving meeting time. After two months of this rule, our weekly meeting time fell by half.

### Engineering documents: state the result and next step

**Before**

> It is worth noting that switching the cache to Redis only addressed read latency: homepage-query P99 latency fell from 820ms to 95ms, but this did not resolve database locking during flash-sale write spikes. Read caching and write queues are two different mechanisms and must not be confused. We have scheduled a Kafka queue for next week to buffer writes. This change not only improved system resilience but also laid the foundation for future high-concurrency architecture.

**After**

> Switching the cache to Redis cut homepage-query P99 latency from 820ms to 95ms. The database still locks during flash-sale write spikes; next week, we'll add a Kafka queue to buffer writes.

### Video lessons: turn screen logs into instructions

**Before**

> At 01:45, the red box on the left of the screen marks the Export button, which the demonstrator proceeds to click. At 01:50, the screen changes to the export settings window, where a green circle marks the CSV option. The instructor says to select UTF-8 with BOM when opening the file in Excel, then click Download. The source link is in the lesson appendix.

**After**

> Click Export and select CSV. If you'll open the file in Excel, choose UTF-8 with BOM, then click Download.
>
> Source segment: 01:45–01:50. See the lesson appendix for the link.

See the [Traditional Chinese examples](references/tw/examples.md) and [bilingual examples](references/bilingual/examples.md) for more cases.

## Install

### Choose a skills directory

These commands require Git and install into Codex's personal skills directory by default. For another tool, change `skillsDir` or `skills_dir` to the corresponding location below.

| Tool | Personal skills directory | Project skills directory |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) | `~/.agents/skills` | `.agents/skills` |
| [Claude Code](https://code.claude.com/docs/en/skills#choose-where-skills-load) | `~/.claude/skills` | `.claude/skills` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills` | `.gemini/skills` |
| [Antigravity](https://antigravity.google/docs/skills) | `~/.gemini/config/skills` | `.agents/skills` |

`~` means your home directory. For Claude Code, replace the first PowerShell line with `$skillsDir = Join-Path $HOME '.claude/skills'`, or the first Shell line with `skills_dir="$HOME/.claude/skills"`.

For a project installation, run from the project root and set `$skillsDir = '.claude/skills'` or `skills_dir=".claude/skills"`. Use the corresponding paths from the table for other tools.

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

After installation, select `im-human` from your tool's skills list. Restart the tool if the skill hasn't appeared yet.

### Updates and manual installation

For a Git installation, run this inside the installed skill's directory:

```sh
git pull --ff-only
```

To install manually, [download the ZIP](https://github.com/susuky/im-human/archive/refs/heads/main.zip), extract it, rename the folder to `im-human`, and place the whole folder in your chosen skills directory. To update a manual installation, replace the files in that same folder with the new version; save a separate copy of any rules you've edited first. If you use an existing installation at `~/.codex/skills/im-human`, update it in place.

## Usage

| Task | Mode | What it does |
| --- | --- | --- |
| Everyday questions, discussing options, explaining code | Voice | Leads with the answer and removes pleasantries, stock phrases, and preemptive explanations |
| Editing an existing draft | Edit | Preserves facts and the author's position while revising wording, sentences, and paragraphs |
| Turning videos, transcripts, code, or specifications into teaching material | Authoring | Organizes principles, steps, and criteria while preserving sources and necessary conditions |

Use `$im-human` in Codex or `/im-human` in Claude Code. Request English output explicitly. For example:

```text
$im-human Make this draft read naturally in English. Preserve numbers, technical conditions, and the author's position.

$im-human Identify up to five places where this document sounds like AI. Explain them in English; leave the draft unchanged.

$im-human Turn this transcript into an illustrated lesson in English. Explain the steps and how readers can check their work.
```

For a long draft, request "keep the length" or "keep every sentence" to use the [long-form editing rules](references/bilingual/operation-manual.md).

## Check documents in batches

[audit_ai_flavor.py](scripts/audit_ai_flavor.py) uses vocabulary, regular expressions, and structural density to flag passages for review, with line numbers and excerpts. It uses the Python 3 standard library and accepts files, directories, and glob patterns.

Run it from the installed `im-human` directory. On macOS or Linux, use `python3` in place of `python` if needed:

```sh
python scripts/audit_ai_flavor.py README.md README.en.md
python scripts/audit_ai_flavor.py "path/to/notes/*.md" --json
python scripts/audit_ai_flavor.py path/to/draft.md --fail-on-review
```

With `--fail-on-review`, the exit code is 1 when a document needs review and 0 when it passes. A missing path or no scannable files returns 2. Review matches in quotations, terminology, or discussions of writing rules in context.

## Rules and examples

| File | Contents |
| --- | --- |
| [SKILL.md](SKILL.md) | Three modes, factual preservation, examples, and a final check |
| [Traditional Chinese patterns](references/tw/patterns.md) | 45 writing patterns and the conditions for revising them |
| [Taiwan localization](references/tw/taiwan-localization.md) | Vocabulary, punctuation, and engineering terminology |
| [Writing contexts](references/tw/scenes.md) | Lessons, PRs, social posts, business messages, and customer support |
| [Structural rules](references/bilingual/structures.md) | Sentence-pattern density and when to retain necessary contrasts |
| [Protected content](references/tw/protected-list.md) | Numbers, quotations, technical passages, and the author's position |
| [English writing](references/bilingual/positive-style.md) | Natural English, paragraph rhythm, and concrete wording |

Maintainers can run the existing checks from the repository root:

```sh
python -m unittest discover -s scripts -p "test_*.py"
```

## License

[MIT](LICENSE) · Copyright (c) 2026 susuky
