"""Compare two local JSON records. No downloads, file lookups from input or writes."""
import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import sys


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def read_record(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique_object)


def validate(record):
    if not isinstance(record, dict):
        raise ValueError("expected an object")
    for field in ("report_id", "version", "scope"):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip() or value != value.strip():
            raise ValueError("missing or invalid " + field)
    files = record.get("files")
    if not isinstance(files, dict) or not files:
        raise ValueError("expected a nonempty file map")
    for name, digest in files.items():
        if not name.strip() or not isinstance(digest, str) or not re.fullmatch("[0-9a-f]{64}", digest):
            raise ValueError("invalid file name or SHA-256")


def compare(approved, receipt, max_age_hours, now):
    validate(approved)
    validate(receipt)
    if max_age_hours <= 0:
        raise ValueError("choose a positive age limit")
    fields = {"report_id", "version", "scope", "files"}
    if set(approved) != fields or set(receipt) != fields | {"checked_at", "evidence"}:
        raise ValueError("unexpected or incomplete record shape")
    if receipt.get("evidence") != "full-body":
        raise ValueError("full-body readback required")
    stamp = receipt.get("checked_at")
    if not isinstance(stamp, str) or not re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", stamp):
        raise ValueError("expected checked_at in UTC, YYYY-MM-DDTHH:MM:SSZ")
    checked = datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    age = now - checked
    issues = [key for key in ("report_id", "version", "scope") if approved[key] != receipt[key]]
    if age < timedelta():
        issues.append("future_time")
    elif age.total_seconds() > max_age_hours * 3600:
        issues.append("expired")
    left, right = approved["files"], receipt["files"]
    changes = {
        "missing": sorted(left.keys() - right.keys()),
        "extra": sorted(right.keys() - left.keys()),
        "changed": sorted(k for k in left.keys() & right.keys() if left[k] != right[k]),
    }
    return {"matches": not issues and not any(changes.values()), "issues": issues,
            "checked_at": stamp, "scope": receipt["scope"], **changes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("approved", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--max-age-hours", type=int, required=True)
    args = parser.parse_args()
    try:
        result = compare(read_record(args.approved), read_record(args.receipt),
                         args.max_age_hours, datetime.now(timezone.utc))
    except (OSError, ValueError, OverflowError, RecursionError) as error:
        print("Invalid evidence:", error, file=sys.stderr)
        return 2
    print(json.dumps(result))
    return 0 if result["matches"] else 1


if __name__ == "__main__":
    sys.exit(main())
