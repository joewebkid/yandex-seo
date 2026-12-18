**English** · [Русский](connect.ru.md) · [Yandex SEO](../README.md)

# Choose how to connect

Start with the least access needed. For a public page, supply its URL. For a [local comparison](example.md), share just the necessary columns. Skip the browser and API setup when these suffice.

## Existing tools

Ask Codex to check which read tools are available. Confirm the account, host, Metrica counter and goal. Use existing browser or MCP connections when they cover the task. Installing the skill alone does not grant account access.

## Local Browser on Windows

Use Windows, Chrome, PowerShell 7, Codex CLI, Git and Node.js with npx. Choose option 2 in the installer or install [Local Browser](https://github.com/joewebkid/local-browser) separately with `npx skills add joewebkid/local-browser -a codex -g`. The two skills are independent.

Start a new Codex session and ask:

> `$yandex-seo` Use `$local-browser` to prepare a profile for Webmaster and Metrica. Show me the configuration before registration and let me sign in myself.

Manual equivalent from PowerShell 7, one command at a time. Skip add for an existing profile and register only if the server is absent. Registration changes your user-level Codex configuration.

```powershell
Set-Location "$HOME\.agents\skills\local-browser"
./scripts/profiles.ps1 list
./scripts/profiles.ps1 add yandex-seo
./scripts/profiles.ps1 config yandex-seo
./scripts/profiles.ps1 register yandex-seo
./scripts/start-browser.ps1 -Profile yandex-seo -Visible
```

1. In the new Chrome window, open only the requested services: [Webmaster](https://webmaster.yandex.ru/), [Metrica](https://metrika.yandex.ru/) or [Wordstat](https://wordstat.yandex.ru/). Sign in yourself. Keep passwords and verification codes out of chat.
2. Close that profile window before starting automation. Start a fresh Codex session after registration. The first server launch downloads Playwright MCP via npx.
3. Ask Codex to use `local_browser_yandex-seo` to check the selected services in read-only mode. Confirm the account, domain, counter, region and dates. Sign-in alone does not give access to every property.
4. If only a chart or a truncated table is visible, use an authorized export or report the coverage limit. If a login challenge appears, return control to the user. Reuse the same profile next time. Use separate IDs for separate clients.

See [profile management and troubleshooting](https://github.com/joewebkid/local-browser/blob/main/references/setup.md). On other platforms use an available browser integration, API or files.

## Direct API access

For unattended report reads, create your own [Yandex OAuth app](https://oauth.yandex.ru/) and follow the official [Metrica](https://yandex.ru/dev/metrika/ru/intro/authorization) or [Webmaster](https://yandex.ru/dev/webmaster/doc/ru/tasks/how-to-get-oauth) authorization instructions. Use the reporting rights needed for your own data. Metrica uses `metrika:read`. For Webmaster use site information access (`webmaster:hostinfo`). This helper does not request site verification.

Provide the matching environment variable through your local secret manager: `YANDEX_METRICA_TOKEN` or `YANDEX_WEBMASTER_TOKEN`. Never paste secrets into chat or commit them. Run only the commands you need from the skill folder. Replace the sample IDs and dates. Select the host ID exactly as returned by hosts.

```sh
python scripts/yandex.py counters
python scripts/yandex.py goals --counter 123456
python scripts/yandex.py visits --counter 123456 --start 2026-10-01 --end 2026-10-07
python scripts/yandex.py hosts
python scripts/yandex.py search --host https:example.org:443 --by url --limit 20 --offset 0
```

The [helper](../scripts/yandex.py) returns JSON. Visits use last-source attribution for Yandex organic search. Search returns one Webmaster monitoring page for the dates supplied by that service. Use `--by query` for queries and page through results using `--offset`. Check coverage, dates and sampling before reporting. This helper does not fetch Wordstat or Alice AI reports. Use the interface or exports for those.

For HTTP 401 or 403, verify the token, permissions and selected property. For 429, wait before retrying. Do not send tokens to third parties.

## Discovery

Restart Codex in the target project. If a custom CODEX_HOME hides global skills, rerun the wizard and opt into copying to `CODEX_HOME/skills`. It skips existing folders. Copies update separately. For project-only installation use `npx skills add joewebkid/yandex-seo -a codex` in the project root.
