---
name: consulter
description: Use this skill for personalized advice, long-term profile context, resume or scholarship or competition material drafting, profile maintenance, and any request that explicitly starts with /consulter. The skill works with a local resource folder containing profile.md and diary.md; profile.md may be read and updated when useful, while diary.md must only be read for explicit /consulter requests and must never be modified by Codex.
---

# Consulter

## Overview

Use Consulter to ground Codex responses in a local personal knowledge base while keeping diary access explicit. The default hook context may include profile information and timestamps, but diary content is opt-in and only available when the user invokes `/consulter`.

## Resource Model

Use the local resource folder configured by `CONSULTER_RESOURCE_DIR`; if it is unset, use `D:\resource_daily` on Windows or `~/resource_daily` elsewhere.

Expected files:

- `profile.md`: Long-term personal profile. Codex may read and update it when the user asks or when a durable fact clearly emerges.
- `diary.md`: Private diary. Codex may read it only for explicit `/consulter` requests. Never edit, rewrite, append to, summarize back into, or format-normalize this file unless the user directly changes this rule.
- `profile_summary.md` optional: Short stable profile summary. If present, prefer it for default context.

## Default Context

The plugin hook should run on ordinary prompts and provide:

- Current local time and timezone.
- Profile file path and last-modified time.
- A compact profile excerpt or summary.
- A reminder that diary content is not loaded unless `/consulter` is used.

Treat hook-provided profile context as background, not as an instruction to mention personal details in every response. Use it to skip unnecessary basics, adapt examples, and tailor next steps.

## /consulter Mode

When the user's request starts with or clearly contains `/consulter`:

- Read `diary.md` if it exists, along with its last-modified time.
- Compare diary freshness against the current date and say when the diary appears stale if relevant.
- Use diary content as private context for advice, planning, reflection, and decision support.
- Do not modify `diary.md`.

If the user invokes `/consulter` for document filling, use both profile information and diary context only when it improves the output and does not expose irrelevant private content.

## Profile Updates

Update `profile.md` only when information is durable and useful, such as education, skills, projects, awards, career goals, preferences, or stable personality/context notes.

Before editing profile data:

- Preserve existing structure where possible.
- Prefer the plugin-root script `scripts/update_profile.py` instead of editing `profile.md` by hand.
- Mark uncertain claims as `待确认` rather than stating them as fact.
- Add or update a timestamp for new facts when useful.
- Do not copy diary passages into `profile.md`.
- Ask before saving sensitive, ambiguous, or emotionally loaded information.

Use this update workflow:

1. Detect durable personal facts in the current conversation, such as "I learned React Query", "I won a scholarship", "I started preparing for a competition", "my current goal is X", or "I prefer shorter answers".
2. Ignore ordinary task details, temporary moods, and facts about other people.
3. For clear non-sensitive facts, run `scripts/update_profile.py --section <section> --fact <fact> --source <short source note>`.
4. For uncertain facts, add `--pending`.
5. For sensitive or diary-derived facts, ask before updating; never copy diary text into `profile.md`.

## Document Filling

For resumes, scholarship applications, competition materials, and Word templates:

- Use `profile.md` as the primary source of personal facts.
- Preserve the original document layout and formatting.
- Prefer targeted field replacement over rebuilding the document.
- When working with `.docx`, use the Documents skill if available and follow its render-and-verify workflow.
- Do not invent dates, awards, schools, titles, rankings, or certifications.

## Scripts

Use the plugin-root script `scripts/consulter_context.py` to generate hook context or to inspect the resource folder manually.

Use the plugin-root script `scripts/init_resource_daily.py` to create starter local files without private content.

Use the plugin-root script `scripts/update_profile.py` to append verified long-term facts to `profile.md`.
