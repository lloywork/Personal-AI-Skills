"""Generate American-English MP3s from a JSON manifest for later Anki import."""

import argparse
import asyncio
import json
import logging
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import NamedTemporaryFile


def load_manifest(path):
    entries = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(entries, list) or not entries:
        raise ValueError("The manifest must be a nonempty JSON array.")
    names = set()
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("Each entry must contain a filename and plain text.")
        name, text = entry.get("filename"), entry.get("text")
        if not isinstance(name, str) or not re.fullmatch(r"anki-cefr-a1-[a-z0-9_-]+\.mp3", name):
            raise ValueError(f"Invalid audio filename: {name!r}")
        if name in names:
            raise ValueError(f"Duplicate audio filename: {name}")
        if not isinstance(text, str) or not text.strip() or re.search(r"<[/!a-zA-Z][^>]*>", text):
            raise ValueError(f"Missing plain speech text or unexpected HTML: {name}")
        names.add(name)
    return entries


def load_edge_tts(package_dir):
    if package_dir is not None:
        package_dir = package_dir.expanduser().resolve()
        if not (package_dir / "edge_tts" / "__init__.py").is_file():
            raise ValueError(f"--edge-tts-path must point to a directory containing edge_tts: {package_dir}")
        sys.path.insert(0, str(package_dir))
    try:
        import edge_tts
    except ModuleNotFoundError as error:
        if error.name != "edge_tts":
            raise
        raise ImportError(
            "edge_tts is unavailable. Use a Python environment with edge_tts or supply --edge-tts-path."
        ) from error

    return edge_tts


def check_mp3(path):
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=format_name,duration", "-of", "json", str(path)],
        check=True, capture_output=True, text=True, timeout=15,
    )
    info = json.loads(probe.stdout)["format"]
    if info.get("format_name") != "mp3" or float(info.get("duration", 0)) <= 0:
        raise ValueError(f"Invalid MP3: {path.name}")


async def make_audio(edge_tts, text, voice, target):
    if target.exists():
        check_mp3(target)
        return
    with NamedTemporaryFile(dir=target.parent, suffix=".part", delete=False) as handle:
        temp = Path(handle.name)
    try:
        for attempt in range(4):
            try:
                speaker = edge_tts.Communicate(
                    text, voice, proxy=os.environ.get("HTTPS_PROXY") or None,
                    connect_timeout=10, receive_timeout=25,
                )
                await speaker.save(temp)
                check_mp3(temp)
                if target.exists():
                    check_mp3(target)
                else:
                    temp.rename(target)
                return
            except Exception as error:
                status = getattr(error, "status", None)
                if attempt == 3 or status in (400, 401, 403, 404):
                    suffix = f" HTTP {status}" if status else ""
                    raise RuntimeError(f"{type(error).__name__}{suffix}") from error
                await asyncio.sleep(2 ** attempt)
    finally:
        temp.unlink(missing_ok=True)


async def run(entries, output_dir, voice, edge_tts):
    logging.getLogger("edge_tts").setLevel(logging.CRITICAL)
    generated, failed = [], []
    for entry in entries:
        name = entry["filename"]
        try:
            await make_audio(edge_tts, entry["text"], voice, output_dir / name)
            generated.append(name)
        except Exception as error:
            failed.append({"filename": name, "error": str(error)})
    print(json.dumps({"voice": voice, "ready": generated, "failed": failed}, ensure_ascii=False))
    return int(bool(failed))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--voice", default="en-US-JennyNeural")
    parser.add_argument("--edge-tts-path", type=Path, help="Directory containing an alternate edge_tts package.")
    args = parser.parse_args()
    if not args.voice.startswith("en-US-"):
        parser.error("Use an en-US voice.")
    if not args.output_dir.is_dir():
        parser.error("The output directory must already exist.")
    if not shutil.which("ffprobe"):
        parser.error("ffprobe must be available on PATH.")
    try:
        entries = load_manifest(args.manifest)
        edge_tts = load_edge_tts(args.edge_tts_path)
        return asyncio.run(run(entries, args.output_dir, args.voice, edge_tts))
    except (ImportError, OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    sys.exit(main())
