#!/usr/bin/env python3
"""Generate deterministic, fictional authentication and API security events."""

import argparse
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE_TIME = datetime(2026, 1, 15, 9, 0, 0, tzinfo=timezone.utc)
NORMAL_IPS = ["192.0.2.10", "192.0.2.11", "198.51.100.20"]
SUSPICIOUS_IPS = ["203.0.113.45", "203.0.113.46"]
USERS = ["ali", "sara", "hamza", "ayesha"]
OBJECT_IDS = ["invoice-1001", "invoice-1002", "profile-204"]


def make_event(rng, index, timestamp, category, event_type, outcome, user, ip,
               endpoint, status, details):
    return {
        "timestamp": timestamp.isoformat().replace("+00:00", "Z"),
        "event_id": f"evt-{index:05d}",
        "category": category,
        "event_type": event_type,
        "outcome": outcome,
        "user": user,
        "source_ip": ip,
        "method": details.get("method", "GET"),
        "endpoint": endpoint,
        "http_status": status,
        "user_agent": "SyntheticLabClient/1.0",
        "details": details,
    }


def generate(count, seed):
    rng = random.Random(seed)
    events = []
    patterns = [
        ("auth", "login_success", "success", 200, "/api/v1/auth/login"),
        ("api", "profile_read", "success", 200, "/api/v1/profile"),
        ("api", "list_invoices", "success", 200, "/api/v1/invoices"),
        ("auth", "login_failure", "failure", 401, "/api/v1/auth/login"),
        ("api", "idor_probe", "denied", 403, "/api/v1/invoices/invoice-1002"),
    ]

    for i in range(count):
        # Deterministic mixture: 70% normal, 20% failed authentication, 10% IDOR probes.
        roll = rng.random()
        timestamp = BASE_TIME + timedelta(seconds=i * 37)
        user = rng.choice(USERS)

        if roll < 0.70:
            event_type = rng.choice(patterns[:3])
            category, name, outcome, status, endpoint = event_type
            ip = rng.choice(NORMAL_IPS)
            details = {"method": "GET" if category == "api" else "POST",
                       "traffic_profile": "baseline"}
        elif roll < 0.90:
            category, name, outcome, status, endpoint = patterns[3]
            ip = rng.choice(SUSPICIOUS_IPS)
            details = {"method": "POST", "reason": "invalid_password",
                       "attempt": rng.randint(2, 8), "traffic_profile": "auth_failure"}
        else:
            category, name, outcome, status, endpoint = patterns[4]
            ip = rng.choice(SUSPICIOUS_IPS)
            target = rng.choice(OBJECT_IDS)
            endpoint = f"/api/v1/invoices/{target}"
            details = {"method": "GET", "reason": "object_not_owned_by_user",
                       "object_id": target, "traffic_profile": "idor_simulation"}

        events.append(make_event(rng, i + 1, timestamp, category, name, outcome,
                                 user, ip, endpoint, status, details))

    return events


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=50, help="number of events (default: 50)")
    parser.add_argument("--seed", type=int, default=42, help="random seed (default: 42)")
    parser.add_argument("--output", default="logs/synthetic_auth_api.jsonl",
                        help="output JSONL path")
    args = parser.parse_args()

    if args.count < 1 or args.count > 100000:
        parser.error("--count must be between 1 and 100000")

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    events = generate(args.count, args.seed)
    with output.open("w", encoding="utf-8", newline="\n") as handle:
        for event in events:
            handle.write(json.dumps(event, sort_keys=True) + "\n")

    print(f"Generated {len(events)} synthetic events: {output}")


if __name__ == "__main__":
    main()
