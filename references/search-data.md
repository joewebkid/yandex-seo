**English** · [Русский](search-data.ru.md) · [Yandex SEO](../README.md)

# Traffic and conversions

[Connections](connect.md) · [CSV walkthrough](example.md)

Use Webmaster for search impressions, clicks, CTR, average position and indexing. Metrica measures visits and goal activity. Wordstat estimates demand in a selected region. A CMS integration status cannot establish whether a URL is indexed.

## Compare periods

1. Match the host, region, device, segment, weekday mix and complete date range. Check seasonality against the prior year if possible. Check export limits, sampling, consent changes, counter and goal history.
2. Identify the largest click losses by URL or query. Inspect impressions, CTR and position separately. If impressions fall at stable positions, check demand, coverage and URL availability. For a CTR drop at comparable positions, inspect snippets and search results.
3. Check affected pages against [indexing and release history](site-audit.md). A drop confined to Yandex cannot identify the cause by itself.
4. If clicks and visits diverge, check attribution, redirects and tracking. If visits hold steady but conversions drop, check goal events and the form before assessing traffic quality. Distinguish goal completions, visits with a goal, accepted leads and confirmed sales. Use CRM evidence for the last two.

## Access and attribution

Use only available, authorized tools. With the optional `yandex_direct_metrika` connector, check `yandex_projects_list`, `yandex_metrika_counters_list` and `yandex_metrika_goals_list` when available. Specify project and counter explicitly. For last-source reporting use `ym:s:lastTrafficSource=='organic' AND ym:s:lastSearchEngineRoot=='yandex'` with a supported report. Match earlier attribution before comparing. Start with daily visits and landing pages.

## Aggregation

Compute CTR from total clicks divided by total impressions. Leave it undefined for zero impressions. Prefer Webmaster's position for the period. If necessary, estimate from daily positions weighted by matching impressions, excluding missing positions and their weights. Label estimates.

Keep query-to-URL relationships only where the source provides them. The monitoring API reports by query or URL. Its `popular_complementary_indicator` is one related item. For a specific page request queries filtered to that URL and check coverage. Independent lists cannot reconstruct the full mapping. Multiple URLs for a query warrant further checks. Look for sustained competition and measurable effects before diagnosing cannibalization.
