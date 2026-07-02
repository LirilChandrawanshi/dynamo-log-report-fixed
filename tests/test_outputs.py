import json
from pathlib import Path


def test_report_saved():
    """Criterion: Save your findings so they can be reviewed."""
    path = Path("/app/report.json")
    assert path.exists(), "no report.json found"
    data = json.loads(path.read_text())
    assert isinstance(data, dict), "report.json is not a JSON object"


def test_total_requests():
    """Criterion: how many requests there were."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == 6


def test_unique_clients():
    """Criterion: the clients involved."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == 3


def test_popular_pages():
    """Criterion: which pages were popular."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == "/index.html"
