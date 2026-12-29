"""Remembers which emails went out today (New York date), so a second crawl on the same day
(a run started by hand, say) updates the site without mailing subscribers again.

  python3 crawler/mailed_today.py check alerts   -> exit 0 if "alerts" already went out today
  python3 crawler/mailed_today.py mark alerts
"""
import datetime as dt
import json
import os
import sys
from zoneinfo import ZoneInfo

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "mail-sent.json")


def today():
    return dt.datetime.now(ZoneInfo("America/New_York")).date().isoformat()


def _load():
    try:
        return json.load(open(PATH))
    except (OSError, ValueError):
        return {}


def sent(kind):
    return _load().get(kind) == today()


def mark(kind):
    d = _load()
    d[kind] = today()
    with open(PATH, "w") as f:
        json.dump(d, f, indent=1, sort_keys=True)


if __name__ == "__main__":
    cmd, kind = sys.argv[1], sys.argv[2]
    if cmd == "check":
        sys.exit(0 if sent(kind) else 1)
    mark(kind)
