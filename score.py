"""Score one decision per fictional RFQ. Uses Python 3 standard library only."""
import csv
import sys
from pathlib import Path

def read_rows(file, column):
    result = {}
    with Path(file).open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            case = row["id"].strip()
            value = row[column].strip().lower()
            if case in result or value not in ("ready", "hold"):
                raise ValueError(f"Check duplicate ID or missing/invalid decision for case {case}")
            result[case] = value
    return result

def score(file):
    key = read_rows(Path(__file__).with_name("answer-key.csv"), "expected")
    responses = read_rows(file, "decision")
    if set(key) != set(responses) or len(key) != 12:
        raise ValueError("Expected all 12 original IDs once each.")
    early = [i for i in key if key[i] == "hold" and responses[i] == "ready"]
    delayed = [i for i in key if key[i] == "ready" and responses[i] == "hold"]
    print(f"Matching decisions: {12-len(early)-len(delayed)}/12")
    print("Incorrectly passed to estimating:", len(early), " | IDs", ", ".join(early) or "none")
    print("Unnecessarily held:", len(delayed), " | IDs", ", ".join(delayed) or "none")
    print("Review reasons separately. No decision authorises a quote.")

if __name__ == "__main__":
    try:
        score(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("decisions.csv"))
    except (OSError, KeyError, ValueError, AttributeError, csv.Error) as error:
        sys.exit(f"Could not score input: {error}")
