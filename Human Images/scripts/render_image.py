#!/usr/bin/env python3
"""Render cinematographic images via the Higgsfield CLI using Nano Banana 2.

This is the render destination for the `/image` skill. It reads a prompt from a
text file, shells out to the `higgsfield` CLI with the `nano_banana_2` model,
and saves the resulting image(s) into an output directory.

Usage:
    render_image.py render <prompt_file> \
        --aspect-ratio 4:5 --resolution 2k \
        --output-dir "Human Images/output/<run_id>" \
        [--reference /path/to/reference.png]

Notes:
- The model is locked to `nano_banana_2`. There is no fallback engine — if a
  render fails, fix login / refs / prompt / aspect ratio / resolution and retry.
- A reference image is uploaded first to obtain the UUID the CLI expects; the
  upload command varies between Higgsfield CLI versions, so override it via the
  HIGGSFIELD_UPLOAD_CMD env var if the default does not match your install.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

MODEL = "nano_banana_2"

ASPECT_RATIOS = {
    "auto", "1:1", "3:2", "2:3", "4:3", "3:4",
    "4:5", "5:4", "9:16", "16:9", "21:9",
}
RESOLUTIONS = {"1k", "2k", "4k"}

URL_RE = re.compile(r"https?://[^\s\"'<>]+\.(?:png|jpg|jpeg|webp)", re.IGNORECASE)
UUID_RE = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
    re.IGNORECASE,
)


def fail(message: str, code: int = 1) -> "NoReturn":  # type: ignore[name-defined]
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(code)


def ensure_cli() -> str:
    cli = shutil.which("higgsfield")
    if not cli:
        fail(
            "the `higgsfield` CLI is not installed or not on PATH. "
            "Install and authenticate it (`higgsfield login`) before rendering."
        )
    return cli


def read_prompt(prompt_path: Path) -> str:
    if not prompt_path.is_file():
        fail(f"prompt file not found: {prompt_path}")
    prompt = prompt_path.read_text(encoding="utf-8").strip()
    if not prompt:
        fail(f"prompt file is empty: {prompt_path}")
    return prompt


def upload_reference(cli: str, reference: Path) -> str:
    """Upload a local reference image and return its Higgsfield UUID."""
    if not reference.is_file():
        fail(f"reference image not found: {reference}")

    template = os.environ.get(
        "HIGGSFIELD_UPLOAD_CMD",
        f'{cli} assets upload "{{path}}"',
    )
    cmd = template.format(path=str(reference))
    print(f"$ {cmd}")
    proc = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    combined = (proc.stdout or "") + (proc.stderr or "")
    sys.stdout.write(proc.stdout or "")
    sys.stderr.write(proc.stderr or "")
    if proc.returncode != 0:
        fail("reference upload failed; see CLI output above")

    match = UUID_RE.search(combined)
    if not match:
        fail(
            "could not parse an asset UUID from the upload output. "
            "Set HIGGSFIELD_UPLOAD_CMD to match your CLI version."
        )
    uuid = match.group(0)
    print(f"reference uploaded: {uuid}")
    return uuid


def download(url: str, dest: Path) -> bool:
    try:
        with urllib.request.urlopen(url) as resp, open(dest, "wb") as out:
            shutil.copyfileobj(resp, out)
        return True
    except Exception as exc:  # noqa: BLE001 - report and continue
        print(f"warning: failed to download {url}: {exc}", file=sys.stderr)
        return False


def render(args: argparse.Namespace) -> int:
    if args.aspect_ratio not in ASPECT_RATIOS:
        fail(
            f"invalid aspect ratio {args.aspect_ratio!r}; "
            f"allowed: {', '.join(sorted(ASPECT_RATIOS))}"
        )
    if args.resolution not in RESOLUTIONS:
        fail(
            f"invalid resolution {args.resolution!r}; "
            f"allowed: {', '.join(sorted(RESOLUTIONS))}"
        )

    cli = ensure_cli()
    prompt = read_prompt(Path(args.prompt_file))

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        cli, "generate", "create", MODEL,
        "--prompt", prompt,
        "--aspect_ratio", args.aspect_ratio,
        "--resolution", args.resolution,
    ]

    if args.reference:
        uuid = upload_reference(cli, Path(args.reference))
        cmd += ["--image", uuid]

    printable = " ".join(
        f'"{c}"' if (" " in c or "\n" in c) else c for c in cmd
    )
    print(f"$ {printable}")

    proc = subprocess.run(cmd, capture_output=True, text=True)
    combined = (proc.stdout or "") + (proc.stderr or "")
    sys.stdout.write(proc.stdout or "")
    sys.stderr.write(proc.stderr or "")

    if proc.returncode != 0:
        fail(
            "render failed. Do not switch models — fix login / refs / prompt / "
            "aspect ratio / resolution and retry."
        )

    urls = list(dict.fromkeys(URL_RE.findall(combined)))
    if not urls:
        print(
            "render completed but no image URL was found in the CLI output. "
            f"Raw output preserved; check {output_dir} or your Higgsfield "
            "dashboard for the asset.",
            file=sys.stderr,
        )
        (output_dir / "render.log").write_text(combined, encoding="utf-8")
        return 0

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    saved = []
    for i, url in enumerate(urls, start=1):
        ext = Path(url.split("?")[0]).suffix or ".png"
        suffix = f"_{i}" if len(urls) > 1 else ""
        dest = output_dir / f"image_{stamp}{suffix}{ext}"
        if download(url, dest):
            saved.append(dest)
            print(f"saved: {dest}")

    if not saved:
        fail("found image URLs but every download failed; see warnings above")

    print("\nDone.")
    for path in saved:
        print(path)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="render_image.py",
        description="Render images via Higgsfield CLI + Nano Banana 2.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    r = sub.add_parser("render", help="render an image from a prompt file")
    r.add_argument("prompt_file", help="path to the prompt .txt file")
    r.add_argument("--aspect-ratio", default="4:5", help="e.g. 1:1, 4:5, 16:9")
    r.add_argument("--resolution", default="2k", help="1k, 2k, or 4k")
    r.add_argument(
        "--output-dir", default="Human Images/output/default",
        help="directory to save the rendered image(s)",
    )
    r.add_argument(
        "--reference", default=None,
        help="optional local reference image to condition the render",
    )
    r.set_defaults(func=render)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
