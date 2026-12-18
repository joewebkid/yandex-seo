---
name: yandex-seo
description: Audit Yandex organic search, indexing, regional visibility, Alice AI mentions and conversions. Compare Webmaster exports, analyze Metrica and Wordstat data, or help connect a dedicated browser profile. Respond in English or Russian.
---

**English** · [Русский](SKILL.ru.md) · [Yandex SEO](README.md)

# Yandex SEO

Respond in the user's language. For Russian requests follow the links in the Russian guide linked above. Preserve original labels and goal names. Use only relevant reports. Start with the requested analysis if enough evidence is available.

## First use and data access

Read [connection options](references/connect.md) when setup is requested or data is missing. Identify the site, host variant, region, reporting period and conversion definition. Ask only for missing choices. Check available tools before suggesting new ones.

On first invocation without a specific task, offer files, public pages, existing tools, a browser or API access. For browser access on Windows, offer to install Local Browser if missing. Ask which of Webmaster, Metrica and Wordstat to connect.

- Use supplied files or public pages directly. For a demo, run the [sample comparison](references/example.md). Never report sample data as live.
- Reuse an authorized browser, connector or read-only API. Avoid requiring a particular MCP or shared infrastructure. Use [the API helper](scripts/yandex.py) only for the chosen reports. Never display tokens.
- If private reports are needed and there is no connection, offer exports, a dedicated Windows profile via `$local-browser`, or personal OAuth. Explain requirements. Install or register tools only with consent. Confirm profile ID before reuse. Check for an existing server, preview the config and register once. The browser may need a new Codex session.
- For manual sign-in, hand the visible profile window to the user. Never handle passwords, codes or session data. Have the user close the manual window before automation. Verify each selected service independently via its matching MCP server. Confirm the account, host, counter and goal before collecting data. Report available, missing and unverified access separately. Disclose truncated reports and never guess unseen rows.

## Investigation

- Read [traffic and conversions](references/search-data.md) for exports or declines. Keep organic search, ads and other channels separate. Compare matched periods and consult relevant releases, keyword lists and prior reports.
- Read [site audit](references/site-audit.md) for indexing, regional targeting, content and competitors. Compare live pages with CMS drafts only where relevant.
- For Alice AI use the Webmaster report if available. State the period and meaning of the reported share. A manual observation is specific to one query and time.
- For services map articles to landing pages and lead goals. For stores separate product views, orders and confirmed sales. Route paid-only requests to advertising tools.

## Return a report

Give the main finding first. Include sources, dates, filters, evidence by URL or query, limitations, ranked hypotheses, next checks and a way to measure the effect. Do not equate correlation with cause. Do not edit the site, change goals, publish or request recrawls without explicit authorization.
