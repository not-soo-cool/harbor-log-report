import json
import re
from pathlib import Path
from collections import Counter

REPORT = Path("/app/report.json")


def expected_report():
    paths = Counter()
    ips = set()
    total = 0

    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            total += 1
            ips.add(line.split()[0])

            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_report_exists():
    assert REPORT.exists(), "report.json was not created"


def test_report_is_valid_json():
    with REPORT.open() as f:
        json.load(f)


def test_report_contents():
    with REPORT.open() as f:
        actual = json.load(f)

    assert actual == expected_report()