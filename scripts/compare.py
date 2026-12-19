"""Compare two compatible Webmaster CSV extracts. Python 3.10+, no network."""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

FIELDS = {
    "url": {"url", "адрес", "страница", "адрес страницы", "url страницы"},
    "query": {"query", "запрос", "поисковый запрос"},
    "impressions": {"impressions", "показы", "показов"},
    "clicks": {"clicks", "клики", "кликов"},
}


def read(path, by):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        first = stream.readline()
        stream.seek(0)
        rows = csv.reader(stream, delimiter=csv.Sniffer().sniff(first, ",;\t").delimiter, strict=True)
        headers = [x.strip().casefold() for x in next(rows)]
        indexes = []
        for field in (by, "impressions", "clicks"):
            matches = [i for i, x in enumerate(headers) if x in FIELDS[field]]
            if len(matches) != 1:
                raise ValueError(f"{path}: expected one {field} column")
            indexes.append(matches[0])
        result = {}
        for row in rows:
            if not row:
                continue
            if len(row) != len(headers):
                raise ValueError(f"{path}:{rows.line_num}: unexpected column count")
            key, *numbers = (row[i].strip() for i in indexes)
            if not key or re.fullmatch(r"(?:grand total|totals?|итого|всего|итог|сумма)(?:\s*[:：].*)?", key.casefold()):
                raise ValueError(f"{path}:{rows.line_num}: remove totals or missing keys")
            counts = result.setdefault(key, [0, 0])
            for i, number in enumerate(numbers):
                if not re.fullmatch(r"[0-9]+|[0-9]{1,3}(?:[ \u00a0\u202f][0-9]{3})+", number):
                    raise ValueError(f"{path}:{rows.line_num}: invalid count")
                counts[i] += int("".join(number.split()))
        if not result:
            raise ValueError(f"{path}: no data rows")
        return result


def metrics(values):
    impressions, clicks = values
    return dict(impressions=impressions, clicks=clicks,
                ctr_pct=round(100 * clicks / impressions, 4) if impressions else None)


def delta(before, after):
    return dict(before=metrics(before), after=metrics(after),
                click_delta=after[1] - before[1],
                ctr_delta_pp=round(100 * (after[1]/after[0] - before[1]/before[0]), 4)
                if before[0] and after[0] else None)


def compare(before, after, by):
    def total(data):
        return [sum(col) for col in zip(*data.values())]
    common = [{by: key, **delta(before[key], after[key])} for key in before.keys() & after.keys()]
    return dict(export_totals=delta(total(before), total(after)),
                matched=sorted(common, key=lambda x: (x["click_delta"], x[by])),
                only_before=sorted(before.keys() - after.keys()),
                only_after=sorted(after.keys() - before.keys()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("--by", choices=["url", "query"], default="url")
    args = parser.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        print(json.dumps(compare(read(args.before, args.by), read(args.after, args.by), args.by),
                         ensure_ascii=False, indent=2))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
