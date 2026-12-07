import csv
import json
import os
import re
import zipfile
import io
from collections import defaultdict
from datetime import datetime

TARGET_PRODUCT = "Money transfer, virtual currency, or money service"
LOCK_PATTERN = re.compile(
    r"freeze|frozen|locked|lock|closed|access|hold|holding|blocked|suspend|suspended|restrict",
    re.IGNORECASE,
)

if os.path.exists("complaints.csv"):
    source_name = "complaints.csv"
    raw_file = open("complaints.csv", mode="r", encoding="utf-8", errors="replace", newline="")
elif os.path.exists("complaints.csv.zip"):
    source_name = "complaints.csv.zip"
    zf = zipfile.ZipFile("complaints.csv.zip", "r")
    csv_inside = [f for f in zf.namelist() if f.endswith(".csv")][0]
    raw_file = io.TextIOWrapper(zf.open(csv_inside, mode="r"), encoding="utf-8", errors="replace", newline="")
else:
    raise FileNotFoundError("Could not find complaints.csv or complaints.csv.zip in this folder!")

reader = csv.DictReader(raw_file)

total_raw_rows = 0
filtered_rows = 0
timely_count = 0
lock_count = 0
lock_timely_count = 0
lock_explanation_only_count = 0
lock_monetary_relief_count = 0
non_lock_count = 0
non_lock_monetary_relief_count = 0
rev_total = 0
rev_timely = 0
rev_lock = 0
rev_explanation_only = 0

yearly_stats = defaultdict(lambda: {"total": 0, "lock_cases": 0, "explanation_only": 0})

for row in reader:
    total_raw_rows += 1
    if row.get("Product") != TARGET_PRODUCT:
        continue

    filtered_rows += 1
    is_timely = (row.get("Timely response?") or "").strip().upper() == "YES"
    response = (row.get("Company response to consumer") or "").strip()
    is_expl_only = response == "Closed with explanation"
    is_monetary = response == "Closed with monetary relief"

    if is_timely:
        timely_count += 1

    issue = row.get("Issue") or ""
    sub_issue = row.get("Sub-issue") or ""
    narrative = row.get("Consumer complaint narrative") or ""

    is_lock = bool(
        LOCK_PATTERN.search(issue)
        or LOCK_PATTERN.search(sub_issue)
        or LOCK_PATTERN.search(narrative)
    )

    if is_lock:
        lock_count += 1
        if is_timely:
            lock_timely_count += 1
        if is_expl_only:
            lock_explanation_only_count += 1
        if is_monetary:
            lock_monetary_relief_count += 1
    else:
        non_lock_count += 1
        if is_monetary:
            non_lock_monetary_relief_count += 1

    company = (row.get("Company") or "").upper()
    if "REVOLUT" in company:
        rev_total += 1
        if is_timely:
            rev_timely += 1
        if is_lock:
            rev_lock += 1
        if is_expl_only:
            rev_explanation_only += 1

    date_str = row.get("Date received") or ""
    if len(date_str) >= 4 and date_str[:4].isdigit():
        yr = int(date_str[:4])
        yearly_stats[yr]["total"] += 1
        if is_lock:
            yearly_stats[yr]["lock_cases"] += 1
        if is_expl_only:
            yearly_stats[yr]["explanation_only"] += 1

raw_file.close()
