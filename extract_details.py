import csv
import json
import re
from collections import Counter

TARGET_PRODUCT = "Money transfer, virtual currency, or money service"
LOCK_PATTERN = re.compile(
    r"freeze|frozen|locked|lock|closed|access|hold|holding|blocked|suspend|suspended|restrict",
    re.IGNORECASE,
)

issue_counts = Counter()
response_counts = Counter()
lock_response_counts = Counter()
revolut_issues = Counter()

with open("complaints.csv", mode="r", encoding="utf-8", errors="replace", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row.get("Product") != TARGET_PRODUCT:
            continue
        issue = (row.get("Issue") or "").strip()
        sub_issue = (row.get("Sub-issue") or "").strip()
        response = (row.get("Company response to consumer") or "").strip()
        narrative = (row.get("Consumer complaint narrative") or "").strip()
        company = (row.get("Company") or "").strip()

        issue_counts[issue] += 1
        response_counts[response] += 1

        is_lock = bool(
            LOCK_PATTERN.search(issue)
            or LOCK_PATTERN.search(sub_issue)
            or LOCK_PATTERN.search(narrative)
        )
        if is_lock:
            lock_response_counts[response] += 1
        if "REVOLUT" in company.upper():
            revolut_issues[issue] += 1

output = {
    "top_5_sector_issues": issue_counts.most_common(5),
    "sector_responses": dict(response_counts),
    "lock_segment_responses": dict(lock_response_counts),
    "revolut_top_issues": revolut_issues.most_common(5),
    "revolut_narratives": [],
    "sector_lock_narratives": []
}

with open("details.json", "w", encoding="utf-8") as out:
    json.dump(output, out, indent=2)
