"""Fetch Google Scholar author metrics through the SerpAPI author endpoint."""

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import URLError
from urllib.parse import parse_qs, urlencode, urlparse
from urllib.request import Request, urlopen

import yaml

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "google_scholar_crawler" / "results"
SERPAPI_URL = "https://serpapi.com/search.json"


def parse_serpapi_profile(payload, scholar_id):
    """Convert a SerpAPI Google Scholar author response to the site's data schema."""
    if payload.get("error"):
        raise ValueError(f"SerpAPI error: {payload['error']}")

    response_id = payload.get("search_parameters", {}).get("author_id")
    if response_id != scholar_id:
        raise ValueError("SerpAPI response did not match the configured Scholar profile")

    name = payload.get("author", {}).get("name")
    table = payload.get("cited_by", {}).get("table", [])
    if not name or len(table) < 3:
        raise ValueError("SerpAPI response is missing the Scholar author metrics")

    metrics = {}
    for row in table:
        for key, value in row.items():
            if isinstance(value, dict) and "all" in value:
                metrics[key] = value["all"]

    required = ("citations", "h_index", "i10_index")
    if any(not isinstance(metrics.get(key), int) or metrics[key] < 0 for key in required):
        raise ValueError("SerpAPI response contains invalid Scholar metrics")

    publications = {}
    for article in payload.get("articles", []):
        paper_id = article.get("citation_id")
        title = article.get("title")
        if not paper_id or not title or not paper_id.startswith(scholar_id + ":"):
            continue
        cited_by = article.get("cited_by", {}).get("value", 0)
        if not isinstance(cited_by, int) or cited_by < 0:
            cited_by = 0
        publications[paper_id] = {
            "author_pub_id": paper_id,
            "bib": {"title": title},
            "num_citations": cited_by,
        }

    return {
        "name": name,
        "scholar_id": scholar_id,
        "citedby": metrics["citations"],
        "hindex": metrics["h_index"],
        "i10index": metrics["i10_index"],
        "publications": publications,
        "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def fetch_profile(api_key, scholar_id):
    """Request one structured author profile from SerpAPI."""
    query = urlencode(
        {
            "engine": "google_scholar_author",
            "author_id": scholar_id,
            "hl": "en",
            "num": 100,
            "api_key": api_key,
        }
    )
    request = Request(
        f"{SERPAPI_URL}?{query}",
        headers={"Accept": "application/json", "User-Agent": "ScholarCitationBadge/1.0"},
    )
    with urlopen(request, timeout=30) as response:
        return parse_serpapi_profile(json.loads(response.read()), scholar_id)


def set_github_output(name, value):
    output_path = os.environ.get("GITHUB_OUTPUT")
    if output_path:
        with open(output_path, "a", encoding="utf-8") as output_file:
            output_file.write(f"{name}={value}\n")


def skip_refresh(message):
    if os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::warning::{message}. Previous data retained.")
        set_github_output("updated", "false")
        return 0
    raise RuntimeError(message)


def main():
    api_key = os.environ.get("SERPAPI_API_KEY")
    if not api_key:
        return skip_refresh("SERPAPI_API_KEY is not configured")

    config = yaml.safe_load((ROOT / "_config.yml").read_text(encoding="utf-8"))
    profile = config["author"]["googlescholar"]
    scholar_id = parse_qs(urlparse(profile).query)["user"][0]
    try:
        author = fetch_profile(api_key, scholar_id)
    except (URLError, TimeoutError, ValueError, json.JSONDecodeError) as error:
        return skip_refresh(f"SerpAPI Scholar refresh failed ({error})")

    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "gs_data.json").write_text(
        json.dumps(author, ensure_ascii=False), encoding="utf-8"
    )
    badge = {
        "schemaVersion": 1,
        "label": "citations",
        "message": str(author["citedby"]),
    }
    (RESULTS / "gs_data_shieldsio.json").write_text(
        json.dumps(badge), encoding="utf-8"
    )
    if os.environ.get("GITHUB_ACTIONS") != "true":
        snapshot = {
            key: author[key] for key in ("citedby", "updated", "scholar_id")
        }
        (ROOT / "_data/scholar.json").write_text(
            json.dumps(snapshot) + "\n", encoding="utf-8"
        )
    print(
        f'{author["name"]}: {author["citedby"]} citations, '
        f'h-index {author["hindex"]}, i10-index {author["i10index"]} '
        f'at {author["updated"]}'
    )
    set_github_output("updated", "true")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
