**English** · [Русский](example.ru.md) · [Yandex SEO](../README.md)

# Compare two exports

From the installed skill directory, run the [comparison helper](../scripts/compare.py) on [before.csv](../examples/before.csv) and [after.csv](../examples/after.csv). The example is synthetic. No network access is required.

```sh
python scripts/compare.py examples/before.csv examples/after.csv
```

Use UTF-8 CSV with a comma, semicolon or tab separator. Map your export to `URL,Impressions,Clicks` or `Query,Impressions,Clicks` and use `--by query` for queries. The sample also demonstrates Russian column aliases. Remove summary rows and overlapping segments. Use whole numbers. Keep each period in its own file. This helper does not read XLSX or check dates and filters for you.

Expect 600 → 460 clicks, 6% → 4.6% CTR and a change of −1.4 percentage points. The catalog lost 160 clicks while the guide gained 20. Both rows have the same impression counts across periods. These figures cannot establish why users clicked less.

Repeated keys are summed. CTR is computed from totals. Zero impressions yield null. Unmatched keys appear in `only_before` or `only_after` without an assumed zero. `export_totals` includes all supplied rows. `matched` compares shared keys only. Before acting, check [coverage and attribution](search-data.md).
