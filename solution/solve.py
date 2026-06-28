#!/usr/bin/env python3
"""
Reference solution for dynamo/log-report.
Parses /app/access.log and writes summary JSON to /app/out.json.
"""
import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
OUT_PATH = Path("/app/out.json")

# Apache Combined Log Format
LINE_RE = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[.*?\] "(?:\S+) (?P<path>\S+) \S+" \d+ \d+'
)

ips, paths = [], []
for line in LOG_PATH.read_text().splitlines():
    m = LINE_RE.match(line.strip())
    if m:
        ips.append(m.group("ip"))
        paths.append(m.group("path"))

top_path = Counter(paths).most_common(1)[0][0] if paths else ""

report = {
    "total_requests": len(paths),
    "unique_ips": len(set(ips)),
    "top_path": top_path,
}

OUT_PATH.write_text(json.dumps(report, indent=2) + "\n")
print(f"Wrote {OUT_PATH}: {report}")
