# Human Images

Render workspace for the `/image` skill (see `.claude/skills/image/SKILL.md`).

## Layout

- `scripts/render_image.py` — render destination. Wraps the Higgsfield CLI with the
  `nano_banana_2` model.
- `output/{run_id}/` — one folder per generation: `prompt.txt` plus the rendered image(s).

## Usage

```bash
python3 "Human Images/scripts/render_image.py" render \
  "Human Images/output/{run_id}/prompt.txt" \
  --aspect-ratio "4:5" --resolution "2k" \
  --output-dir "Human Images/output/{run_id}"
```

With a reference image, add `--reference "/path/to/reference.png"`.

## Requirements

- The `higgsfield` CLI installed and on `PATH`, authenticated via `higgsfield login`.
- The model is locked to `nano_banana_2` — there is no fallback engine. If a render fails,
  fix login / refs / prompt / aspect ratio / resolution and retry.
- If reference upload fails to return an asset UUID, override the upload command with the
  `HIGGSFIELD_UPLOAD_CMD` env var (use `{path}` as the placeholder).
