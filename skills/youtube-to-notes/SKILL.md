---
name: youtube-to-notes
description: Turn any YouTube video into detailed chapter-by-chapter study notes. Use when the user gives a YouTube link and a language and wants a transcript, summary, notes, or cheat sheet from a video, course, or tutorial.
---

# YouTube to Notes

Built for courses and tutorials. Works for any YouTube video.
For people who find it hard to take notes while watching.

## Inputs (only these two)
1. YouTube link
2. Notes language (e.g. English, Arabic, English + Arabic)
If language is missing, ask once. Figure out everything else yourself.

## Workflow — follow in order, do not skip
1. Run: `python scripts/youtube_to_notes.py "<link>" --language "<language>"`
   - Install deps if needed: `pip install yt-dlp youtube-transcript-api`
2. Check the output folder:
   - Chapters exist -> one transcript file per chapter.
   - No chapters -> one `00 - Full Transcript.txt`. For analysis only, split it internally into ~20-minute chunks, extract each, merge into one notes file. The user still receives the one long transcript.
3. For EACH chapter/chunk, read the full transcript file and write notes using `references/extraction.md`. One chapter at a time. Never summarize the whole video in one pass.
4. Save notes as `notes/NN - Chapter Name - Notes.md` in the requested language. Keep technical terms in English, add translation if the language asks for it.
5. Re-zip the folder. Report: video title, chapter count, files created, ZIP path.
6. Offer next steps only after delivery: master summary, cheat sheet, quiz.

## Rules
- Lossless extraction, not short summary. Keep examples, steps, rules, warnings.
- Keep a timestamp on every important point.
- Never invent content not in the transcript. If unsure, keep it and mark it.
- If transcript is unavailable, say so clearly and suggest enabling captions / another video. Do not fabricate.
- Works in any coding agent: Claude Code, Codex, Cursor, Gemini CLI, others. Use only shell + file tools available to you.
