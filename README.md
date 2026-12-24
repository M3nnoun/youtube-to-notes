# YouTube to Notes

![YouTube to Notes](assets/hero.jpg)

> **Give it a YouTube link + a language. Get detailed, chapter-by-chapter study notes.**
>
> Built for courses and tutorials. Works for any YouTube video.

[![Works with Claude Code](https://img.shields.io/badge/Claude_Code-ready-blue)](#use-with-coding-agents)
[![Works with Codex](https://img.shields.io/badge/Codex-ready-green)](#use-with-coding-agents)
[![Any Agent](https://img.shields.io/badge/Any_Coding_Agent-ready-purple)](#use-with-coding-agents)
[![Python](https://img.shields.io/badge/Python-3.9%2B-yellow)](#quick-start)


## Install

**Option A — one command:**
```bash
npx skills add M3nnoun/youtube-to-notes
```

**Option B — paste the GitHub URL into your coding agent:**
```text
Install this skill for me from https://github.com/M3nnoun/youtube-to-notes
Read its README.md, find skills/youtube-to-notes/SKILL.md, install it in the correct skills folder for this agent (.claude/skills/ for Claude Code, .agents/skills/ for Codex and most others), install requirements.txt, and confirm.
```

## The Problem

You watch an 8-hour tutorial. You try to take notes while watching. You pause, rewind, write, fall behind, and give up. At the end you remember 10% and your notes are a mess.

Asking an AI to "summarize this video" does not fix it. A short summary deletes the examples, steps, rules, and warnings — exactly the parts you needed.

## The Solution

![How it works](assets/how-it-works.jpg)

**YouTube to Notes does not summarize first. It extracts first.**

1. **Download** — title, chapters, and full transcript with timestamps
2. **Split** — by chapters if they exist, one full transcript file if they do not
3. **Analyze** — a lossless extraction for every chapter, one by one
4. **Deliver** — transcripts + notes in one ZIP

## Features

- ✅ **Any YouTube video** — course, tutorial, lecture, podcast, interview, documentary
- ✅ **Built for courses** — designed for long tutorials where note-taking is hard
- ✅ **Only 2 inputs** — YouTube link + notes language. It figures out the rest
- ✅ **Chapter-aware** — splits by real YouTube chapters when available
- ✅ **No chapters? No problem** — one long `Full Transcript.txt`, internally chunked by time for analysis, merged back into one notes file
- ✅ **Lossless extraction, not short summary** — concepts, definitions, steps, examples, rules, mistakes, tools, checklists
- ✅ **Timestamps kept** — every important point links back to the exact minute
- ✅ **Your language** — English, Arabic, English + Arabic, or any language you specify
- ✅ **Agent-agnostic** — one `SKILL.md` works in Claude Code, Codex, Cursor, Gemini CLI, and other coding agents
- ✅ **NotebookLM-ready** — upload the chapter `.txt` files as separate sources

## How It Works

```mermaid
flowchart LR
    A[YouTube Link + Language] --> B[Download Transcript]
    B --> C{Has Chapters?}
    C -->|Yes| D[Split by Chapter]
    C -->|No| E[One Full Transcript]
    D --> F[Extract Notes per Chapter]
    E --> G[Chunk by Time, Extract, Merge]
    F --> H[ZIP: Transcripts + Notes]
    G --> H
```

<details>
<summary><b>Click: What does lossless extraction mean?</b></summary>

A summary asks: "What is this about?" and deletes detail.
Lossless extraction asks: "What was taught?" and keeps detail.

Every chapter note contains: goal, concepts and definitions, steps in order, rules and frameworks, every example and its lesson, mistakes and warnings, tools mentioned, and an apply-it checklist — with timestamps.
</details>

<details>
<summary><b>Click: Example output</b></summary>

```text
My Course Title/
  transcripts/
    00 - INDEX.txt
    01 - Introduction.txt
    02 - Core Concepts.txt
  notes/
    01 - Introduction - Notes.md
    02 - Core Concepts - Notes.md
  My Course Title.zip
```
</details>

## Quick Start

```bash
pip install yt-dlp youtube-transcript-api
python scripts/youtube_to_notes.py "https://www.youtube.com/watch?v=VIDEO_ID" --language English
```

Then ask your coding agent:

```text
Use the youtube-to-notes skill. Link: <paste link>. Language: English.
```

## Use With Coding Agents

This project is intentionally agent-agnostic. The brain is `SKILL.md` — plain Markdown instructions any agent can read. No vendor lock-in.

| Agent | How to use |
|---|---|
| **Claude Code** | Copy `SKILL.md` to `.claude/skills/youtube-to-notes/SKILL.md`, or point Claude at this folder |
| **Codex** | `AGENTS.md` in this repo points Codex to `SKILL.md` automatically |
| **Cursor / Windsurf / others** | Add `SKILL.md` as a rule/context file |
| **Any chat LLM** | Paste `SKILL.md` + the chapter transcript |
| **NotebookLM** | Unzip, upload chapter `.txt` files as separate sources, use `prompts/extraction.md` per chapter |

## Project Structure

This repo follows the common Agent Skills publishing format: `README.md` in the root, and the skill itself in `skills/<skill-name>/`. The same `SKILL.md` is what every coding agent reads — only the install folder differs per agent (`.claude/skills/` for Claude Code, `.agents/skills/` for Codex and most others).

```text
youtube-to-notes/                  <- GitHub repo root
  README.md                        <- root, separate. Start here.
  LICENSE
  assets/                          <- README images (black / white / red)
    hero.jpg
    how-it-works.jpg
    study-notes.jpg
  skills/                          <- standard skills folder
    youtube-to-notes/              <- one skill = one folder, name matches SKILL.md
      SKILL.md                     <- required: frontmatter + instructions
      requirements.txt
      scripts/                     <- optional: executable code
        youtube_to_notes.py
      references/                  <- optional: docs loaded on demand
        extraction.md
      assets/                      <- optional: skill templates/resources
```

## Roadmap

- [x] Transcript download + chapter split + ZIP
- [x] Lossless extraction per chapter
- [ ] Master summary from all chapter notes
- [ ] One-page cheat sheet
- [ ] Quiz / test generator
- [ ] PDF export

![Study with confidence](assets/study-notes.jpg)

## License

MIT — use it, fork it, learn from it.
