#!/usr/bin/env python3
"""Download every known project screenshot from the original portfolio.
Run: python3 download_assets.py
The explicit manifest includes the full galleries (not only each project's first image).
"""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).resolve().parent
SITE = "https://ramprasadportfolio.web.app"

# These filenames are taken from the original site's project galleries.
PROJECTS = {
    "zukaz": ("jpg", ["01", "02", "03", "04", "05", "06", "07", "08"]),
    "verimoto": ("jpg", ["01", "03", "04"]),  # Original gallery skips 02
    "gameon": ("png", ["01", "02", "03", "04"]),
    "envi": ("jpg", ["01", "02", "03", "04"]),
    "catstacam": ("png", ["01", "02", "03", "04"]),
    "stevie": ("png", ["01", "02", "03", "04"]),
    "manly_parking": ("jpg", ["01", "02", "03", "04"]),
    "anpr": ("png", ["01", "02", "03", "04"]),
    "geople": ("png", ["01", "02", "03", "04", "05", "06", "07", "08"]),
    "supersafe": ("png", ["01", "02", "03", "04"]),
    "marketinfo": ("png", ["01", "02", "03", "04"]),
    "geonotify": ("png", ["01", "02", "03", "04"]),
}


def download(url: str) -> bytes:
    request = Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; PortfolioAssetDownloader/2.0)"})
    with urlopen(request, timeout=40) as response:
        return response.read()


def main() -> None:
    total = sum(len(names) for _, names in PROJECTS.values())
    downloaded = 0
    failures = []
    for project, (extension, names) in PROJECTS.items():
        folder = ROOT / "assets" / "projects" / project
        folder.mkdir(parents=True, exist_ok=True)
        for name in names:
            relative = f"img/portfolio/{project}/{name}.{extension}"
            url = f"{SITE}/{relative}"
            destination = folder / f"{name}.{extension}"
            try:
                data = download(url)
                if not data:
                    raise ValueError("empty response")
                destination.write_bytes(data)
                downloaded += 1
                print(f"[{downloaded}/{total}] {project}/{name}.{extension} ({len(data):,} bytes)")
            except (HTTPError, URLError, TimeoutError, ValueError) as error:
                failures.append((url, str(error)))
                print(f"FAILED {url}: {error}")

    print(f"\nDownloaded {downloaded} of {total} known screenshots.")
    if failures:
        print(f"{len(failures)} download(s) failed. Re-run the script when the source site is reachable.")
        raise SystemExit(1)
    print("All project screenshots are stored locally under assets/projects/.")


if __name__ == "__main__":
    main()
