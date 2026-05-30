# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is the landing page for **SobremesaIdeias** (`promptando1`) — a single-file static site
currently showing an animated "PROMPTANDO…" placeholder ("coming soon") screen in Brazilian
Portuguese (`lang="pt-BR"`). The site is deployed via **Netlify** (the initial commit is
"Initial commit via Netlify").

## Structure

The entire site lives in `index.html`. There is **no build step, no package manager, no
dependencies, and no test suite** — everything (HTML, CSS, animations) is inlined in that one
file. The only external resource is the `Libre Baskerville` Google Font, loaded via `<link>`.

## Developing

- **Preview locally**: open `index.html` directly in a browser, or serve the directory with any
  static server (e.g. `python3 -m http.server`).
- **Deploy**: pushing to the repo triggers a Netlify deploy. The deployed site is the raw
  static file(s) — no compilation occurs.

## Skills

- **`/image`** (`.claude/skills/image/SKILL.md`) — a director-of-photography image generator.
  It infers camera/lens/light/mood from a short brief, asks only for aspect ratio and size,
  writes the final prompt, and renders via the **Higgsfield CLI + Nano Banana 2**
  (`nano_banana_2`). Render destination and helper live under `Human Images/`:
  - `Human Images/scripts/render_image.py` — wraps `higgsfield generate create nano_banana_2`;
    reads a prompt file, validates aspect ratio (`auto, 1:1, 3:2, 2:3, 4:3, 3:4, 4:5, 5:4,
    9:16, 16:9, 21:9`) and resolution (`1k, 2k, 4k`), optionally uploads a reference image,
    and saves output. Requires the `higgsfield` CLI installed and authenticated; the model
    is locked — there is no fallback engine.
  - `Human Images/output/{run_id}/` — per-run prompt (`prompt.txt`) and rendered images.

  This skill is self-contained and unrelated to the landing page itself.

## Conventions

- CSS lives in a single `<style>` block in the `<head>` and is driven by CSS custom properties
  declared in `:root` (`--bg`, `--text`, `--serif`, `--ease`, etc.). Reuse these variables
  rather than hardcoding colors/fonts.
- Visual design language: dark teal background (`--bg: #1E282D`), cream text (`--text: #F4F5D7`),
  italic serif headline in red (`#E42E12`), an animated film-grain overlay (`body::after`), and
  per-letter staggered entrance animations on the centered word.
- Content is in Portuguese; keep copy and `lang` attribute consistent.
- The footer email is obfuscated by Cloudflare's email-protection (`__cf_email__` / `data-cfemail`).
  This markup is injected/managed by Cloudflare — do not hand-edit the encoded token; change the
  underlying address through the deploy/hosting layer instead.
