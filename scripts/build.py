"""Assemble the public Cloudflare Pages directory from an explicit file list."""
import argparse
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_FILES = (
    "index.html", "404.html", "_headers", "robots.txt", "sitemap.xml",
    "style.css", "site.js", "favicon.svg", "og-cover.jpg", "stage.webp",
    "hau-truong-ai.png",
)


def build(destination):
    destination = destination.resolve()
    if destination == ROOT or destination in ROOT.parents:
        raise SystemExit("Choose a dedicated output directory.")
    inputs = [ROOT / name for name in PUBLIC_FILES]
    for source in inputs:
        if source.is_symlink() or not source.is_file():
            raise SystemExit(f"Missing or linked public file: {source.name}")
    destination.mkdir(parents=True, exist_ok=True)
    for item in destination.iterdir():
        if item.is_symlink() or not item.is_file() or item.name not in PUBLIC_FILES:
            raise SystemExit(f"Unexpected output entry: {item.name}. Choose an empty directory.")
    for source in inputs:
        shutil.copyfile(source, destination / source.name)
    print(f"{len(inputs)} public files in {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", nargs="?", type=Path, default=ROOT / "dist")
    build(parser.parse_args().destination)
