import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from compare import read, compare
from yandex import fetch, parse, NoRedirect


class TestSkill(unittest.TestCase):
    def test_example(self):
        a,b = [read(ROOT/"examples"/(x+".csv"), "url") for x in ("before","after")]
        data = compare(a,b,"url")
        self.assertEqual(data["export_totals"]["click_delta"],-140)
        self.assertEqual(data["export_totals"]["ctr_delta_pp"],-1.4)
        self.assertEqual([x["click_delta"] for x in data["matched"]],[-160,20])

    def test_missing_and_zero(self):
        d = compare({"a":[0,0],"b":[1,1]}, {"a":[1,1],"c":[4,2]}, "url")
        self.assertIsNone(d["matched"][0]["ctr_delta_pp"])
        self.assertEqual((d["only_before"],d["only_after"]),(["b"],["c"]))

    def test_csv(self):
        with TemporaryDirectory() as folder:
            p = Path(folder)/"a.csv"
            p.write_text('Query,Clicks,Impressions\n"a,b",1,100\n"a,b",3,1 000',encoding="utf-8-sig")
            self.assertEqual(read(p,"query"),{"a,b":[1100,4]})
            with self.assertRaises(ValueError):
                read(p,"url")
            p.write_text("URL;Показы;Клики\n/;10;-1",encoding="utf8")
            with self.assertRaises(ValueError):
                read(p,"url")

    def test_totals(self):
        with TemporaryDirectory() as folder:
            p = Path(folder)/"data.csv"
            for label in ["Итого:", "ВСЕГО :", "Total:", "Grand total", "Итого: 2"]:
                p.write_text("URL;Показы;Клики\n/page;100;5\n"+label+";100;5", encoding="utf8")
                with self.assertRaisesRegex(ValueError, "remove totals"):
                    read(p,"url")

    def test_search_request(self):
        calls=[]
        def fake(*args):
            calls.append(args)
            return {"user_id":42}
        fetch(parse(["search","--host","https:example.org:443","--by","query"]),{"YANDEX_WEBMASTER_TOKEN":"fixture"},fake)
        self.assertEqual(calls[-1][2]["text_indicator"],"QUERY")
        self.assertIn("/42/hosts/https:example.org:443/query-analytics/list",calls[-1][0])

    def test_visits(self):
        url = fetch(parse("visits --counter 44 --start 2026-10-01 --end 2026-10-07".split()),
                    {"YANDEX_METRICA_TOKEN":"fixture"}, lambda url, token:url)
        params = parse_qs(urlsplit(url).query)
        self.assertEqual(params["ids"],["44"])
        self.assertIn("organic",params["filters"][0])

    def test_no_access(self):
        with self.assertRaises(ValueError):
            fetch(parse(["hosts"]),{})
        self.assertIsNone(NoRedirect().redirect_request(None))

if __name__ == "__main__":
    unittest.main()
