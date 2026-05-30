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
