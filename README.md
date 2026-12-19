**English** · [Русский](README.ru.md)

# Yandex SEO for Codex

Which pages lost clicks? Did visitors stop arriving, or did the contact form stop recording leads? Use Yandex SEO to trace a change from search impressions to landing pages and business outcomes.

[Choose a connection](references/connect.md) · [Try the sample](references/example.md) · [Run a site audit](references/site-audit.md)

## Shared installer

[Choose one installation method](https://github.com/joewebkid/codex-skills). Git, Codex CLI, Node.js 22.16+.

```sh
npx github:joewebkid/codex-skills install yandex-seo --en
```

Analyze exports offline or connect your own Yandex account. Local Browser is optional.

## Quick start

With Git and Node.js 20+ installed, run the interactive installer in a terminal.

```sh
npx github:joewebkid/yandex-seo
```

Choose English, select a data source and confirm the installation for your user account. On Windows, the browser option offers to install [Local Browser](https://github.com/joewebkid/local-browser) alongside the skill. The wizard prints a prompt for the next Codex session. You control registration and sign-in.

If you only want the skill, use the standard command instead. It skips the wizard. For this project only, omit `-g`.

```sh
npx skills add joewebkid/yandex-seo -a codex -g
```

## Pick a workflow

| What you have | What you can check |
| --- | --- |
| A public website | Redirects, indexing directives, canonical URLs, sitemap and regional signals |
| Two CSV files | Click changes, weighted CTR and pages missing from either export |
| A browser signed in to Yandex | Reports your account can access in Webmaster, Metrica and Wordstat |
| An existing connector or personal OAuth access | Repeatable report reads for the chosen site and counter |

The skill includes no accounts or shared credentials. Optional scripts use Python 3.10+ and its standard library. The browser workflow needs no API token.

## A sample diagnosis

In the [included example](references/example.md), both periods have 10,000 impressions.

| Page | Previous clicks | Current clicks | Change |
| --- | ---: | ---: | ---: |
| /catalog | 400 | 240 | −160 |
| /guide | 200 | 220 | +20 |
| **Total** | **600** | **460** | **−140** |

The catalog accounts for the decline. Its CTR fell from 5% to 3%. Check whether the ranking, query mix or search results changed before editing the title.

## Prompts to try

> `$yandex-seo` Check which Yandex reports I can access. Ask me to select a site and counter. Read only.

> `$yandex-seo` Compare the last two complete weeks. Separate organic search from paid traffic and show where clicks, visits and goal completions diverge.

> `$yandex-seo` Check this landing page for indexing issues. Show the evidence for each finding and how to verify the proposed fix.

## Guides

[Connections and permissions](references/connect.md) · [CSV example](references/example.md) · [Traffic and conversions](references/search-data.md) · [Technical SEO and competitors](references/site-audit.md) · [Skill instructions](SKILL.md)
