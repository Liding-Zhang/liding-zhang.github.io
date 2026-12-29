"""Fetch the public Scholar profile once and publish the site's citation data."""

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import URLError
from urllib.parse import parse_qs, urlparse
from urllib.request import Request, urlopen

import yaml
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "google_scholar_crawler" / "results"


def parse_profile(html, scholar_id):
    page = BeautifulSoup(html, "html.parser")
    name = page.select_one("#gsc_prf_in")
    rows = page.select("#gsc_rsb_st tbody tr")
    if not name or len(rows) < 3 or rows[0].td.get_text(strip=True) != "Citations":
        raise ValueError("No Scholar citation table found, keeping previous data")

    def number(cell):
        return int(cell.get_text(strip=True).replace(",", ""))

    # The first numeric column is the all-time total, the second is recent.
    total, hindex, i10index = [number(row.select_one(".gsc_rsb_std")) for row in rows[:3]]
    if total < 0:
        raise ValueError("Invalid citation count")

    publications = {}
    for row in page.select("#gsc_a_b .gsc_a_tr"):
        title = row.select_one("a.gsc_a_at")
        if not title:
            continue
        paper_id = parse_qs(urlparse(title["href"]).query)["citation_for_view"][0]
        if not paper_id.startswith(scholar_id + ":"):
            raise ValueError("Unexpected Scholar profile")
        count = row.select_one(".gsc_a_ac")
        publications[paper_id] = {
            "author_pub_id": paper_id,
            "bib": {"title": title.get_text(strip=True)},
            "num_citations": number(count) if count and count.get_text(strip=True) else 0,
        }

    return {
        "name": name.get_text(strip=True),
        "scholar_id": scholar_id,
        "citedby": total,
        "hindex": hindex,
        "i10index": i10index,
        "publications": publications,
        "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def set_github_output(name, value):
    output_path = os.environ.get("GITHUB_OUTPUT")
    if output_path:
        with open(output_path, "a", encoding="utf-8") as output_file:
            output_file.write(f"{name}={value}\n")


def main():
    config = yaml.safe_load((ROOT / "_config.yml").read_text())
    profile = config["author"]["googlescholar"]
    scholar_id = parse_qs(urlparse(profile).query)["user"][0]
    request = Request(profile + "&pagesize=100", headers={
        "User-Agent": "ScholarCitationBadge/1.0 (+https://liding-zhang.github.io/)",
        "Accept-Language": "en",
    })
    try:
        with urlopen(request, timeout=20) as response:
            author = parse_profile(response.read(), scholar_id)
    except (URLError, TimeoutError, ValueError) as error:
        if os.environ.get("GITHUB_ACTIONS") == "true":
            print(f"::warning::Scholar refresh was blocked or unavailable ({error}). Previous data retained.")
            set_github_output("updated", "false")
            return 0
        raise

    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "gs_data.json").write_text(json.dumps(author, ensure_ascii=False))
    badge = {"schemaVersion": 1, "label": "citations", "message": str(author["citedby"])}
    (RESULTS / "gs_data_shieldsio.json").write_text(json.dumps(badge))
    if os.environ.get("GITHUB_ACTIONS") != "true":
        # Jekyll can render this local snapshot even before the first Actions run.
        snapshot = {key: author[key] for key in ("citedby", "updated", "scholar_id")}
        (ROOT / "_data/scholar.json").write_text(json.dumps(snapshot) + "\n")
    print(f'{author["name"]}: {author["citedby"]} citations at {author["updated"]}')
    set_github_output("updated", "true")
    return 0


if __name__ == "__main__":
    main()
