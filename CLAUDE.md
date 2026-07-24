# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository overview

This repository (`Dsa_sheet`) is currently just a container/workspace, not a software project with a build system. There are no source files, package manifests, or test suites — `1.py` is an empty placeholder and the top-level `README.md` contains only the repo title.

The one substantive thing here is `algo-sensei/`, a **Claude Code skill** (a personal LeetCode/DSA mentor) checked out as a nested git repository (it has its own `.git`, distinct from the top-level repo). There is no build, lint, or test tooling anywhere in this repo — do not assume npm/pip/etc. workflows exist.

## Working with `algo-sensei/`

`algo-sensei` is a prompt-based Claude Code skill, not application code. Its logic lives entirely in Markdown instruction files consumed by Claude at runtime — there is nothing to compile or execute.

Structure:
- `SKILL.md` — the entry point. Defines the skill's frontmatter (`name`, `description`) and an intelligence-routing layer that inspects the user's request and dispatches to one of five modes based on trigger phrases.
- `modes/*.md` — one file per mode, loaded on demand by `SKILL.md`:
  - `tutor-mode.md` — concept explanations for beginners
  - `hint-mode.md` — 5-level progressive hint system (observation → pattern → approach → technique → pseudocode)
  - `review-mode.md` — code review (correctness, complexity, quality, edge cases)
  - `interview-mode.md` — mock interview roleplay with rubric-based feedback
  - `pattern-mapper-mode.md` — teaches pattern recognition (Two Pointers, Sliding Window, DP, Graphs, etc.) rather than memorized templates
- `templates/solutions/solution-template.md` — the required structure for any full solution write-up (problem statement → pattern ID → brute force → optimized approach with walkthrough → complexity analysis → edge cases → common mistakes → similar problems). Language-agnostic; code samples adapt to whatever language the user requests.
- `docs/dsa-cheatsheet.md` — quick-reference complexity/pattern cheatsheet used as supporting material by the modes.

When editing this skill:
- Keep `SKILL.md`'s mode-detection rules and the per-mode files consistent — `SKILL.md` only describes *when* to load a mode file, the actual behavior lives in `modes/*.md`.
- Preserve the core teaching philosophy stated throughout: Socratic method, progressive disclosure, pattern recognition over memorization, and never handing out complete solutions without explanation (see "Ethics & Learning" in `SKILL.md`).
- Follow the existing solution structure in `templates/solutions/solution-template.md` if adding/changing solution formatting — it's referenced by name from `SKILL.md`.
- `algo-sensei/` is its own git repository nested inside this one; commits to it are independent of the top-level `Dsa_sheet` repo history.

This skill is also invocable directly in this session as `algo-sensei` (see the Skill tool) for problem explanations, hints, code review, mock interviews, and pattern recognition — invoke it rather than re-deriving this behavior manually.
