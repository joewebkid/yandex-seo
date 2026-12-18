"""Read selected reports from the official Yandex APIs. Python 3.10+."""
import argparse
import datetime
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

METRICA = "https://api-metrika.yandex.net"
WEBMASTER = "https://api.webmaster.yandex.net/v4/user"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def request(url, token, body=None):
    if not token:
        raise ValueError("OAuth token missing / Нет токена OAuth")
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": "OAuth " + token,
                                          "Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.build_opener(NoRedirect).open(req, timeout=30) as response:
        return json.load(response)


def fetch(args, env, call=request):
    if args.command in ("counters", "visits", "goals"):
        token = env.get("YANDEX_METRICA_TOKEN")
        if args.command == "counters":
            data = call(METRICA + "/management/v1/counters", token)
            return {"rows": data.get("rows"), "counters": [
                {k: c.get(k) for k in ("id", "site", "name")} for c in data["counters"]]}
        if args.counter < 1:
            raise ValueError("Invalid counter / Проверьте счётчик")
        if args.command == "goals":
            data = call(f"{METRICA}/management/v1/counter/{args.counter}/goals", token)
            return [{"id": g["id"], "name": g["name"]} for g in data["goals"]]
        if args.start > args.end:
            raise ValueError("Invalid date range / Проверьте даты")
        params = dict(ids=args.counter, date1=args.start, date2=args.end,
                      dimensions="ym:s:date", metrics="ym:s:visits", limit=10000,
                      filters="ym:s:lastTrafficSource=='organic' AND ym:s:lastSearchEngineRoot=='yandex'")
        return call(METRICA + "/stat/v1/data?" + urllib.parse.urlencode(params), token)
    token = env.get("YANDEX_WEBMASTER_TOKEN")
    uid = int(call(WEBMASTER, token)["user_id"])
    prefix = f"{WEBMASTER}/{uid}/hosts"
    if args.command == "hosts":
        return [{k: h.get(k) for k in ("host_id", "unicode_host_url", "verified")}
                for h in call(prefix, token)["hosts"]]
    host = urllib.parse.quote(args.host, safe=":")
    return call(f"{prefix}/{host}/query-analytics/list", token,
                dict(text_indicator=args.by.upper(), limit=args.limit, offset=args.offset))


def parse(argv=None):
    p = argparse.ArgumentParser(description="Read-only reports / Отчёты только для чтения")
    commands = p.add_subparsers(dest="command", required=True)
    for name in ("hosts", "counters", "goals", "visits", "search"):
        sub = commands.add_parser(name)
        if name in ("goals", "visits"):
            sub.add_argument("--counter", type=int, required=True)
        if name == "visits":
            for date in ("--start", "--end"):
                sub.add_argument(date, type=datetime.date.fromisoformat, required=True)
        if name == "search":
            sub.add_argument("--host", required=True)
            sub.add_argument("--by", choices=["url", "query"], default="url")
            sub.add_argument("--limit", type=int, default=20)
            sub.add_argument("--offset", type=int, default=0)
    args = p.parse_args(argv)
    if args.command == "search" and (args.offset < 0 or not 1 <= args.limit <= 100):
        p.error("offset >= 0, limit 1..100")
    return args


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(json.dumps(fetch(parse(), os.environ), ensure_ascii=False, indent=2))
    except urllib.error.HTTPError as error:
        sys.exit(f"Yandex HTTP {error.code}. Check permissions, parameters and quota. / Проверьте доступ, параметры и квоту.")
    except (OSError, KeyError, ValueError, TypeError):
        sys.exit("Check OAuth, network and report format. / Проверьте OAuth, сеть и формат отчёта.")
