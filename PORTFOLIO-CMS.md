# Website CMS

Homepage: https://jk2001-king.github.io/
Content database: https://app.notion.com/p/43ea43a3e4328117b33ad32b0bfb45f3
About Me is a separate link; its contents and permissions are not synchronized.

## Publishing
- Open the content database. Choose Kind (Research, Systems, Competition, Paper, News, Note).
- Fill Name/Korean title, Period, Sort date (YYYY, YYYY-MM, YYYY-MM-DD), Summary EN/KO, optionally details, outcome, tags and public link.
- Keep Slug unique and stable (lowercase words separated by hyphens). A blank slug uses the page ID.
- Check Publish only for information intended for the public Internet. Uncheck to remove at next successful synchronization. Featured controls selected projects and recent news; dates determine their order.
- Only the explicit fields listed in manage_portfolio.py are read. Page bodies, files, private About Me content are not synced. Missing translation falls back to the other language.
- Changes to published content may remain in caches or archive history even if subsequently unpublished.

## One-time hookup
Create an internal Notion integration with Read content permission, connect it only to the Website CMS database, and add Actions secrets NOTION_TOKEN and NOTION_DATA_SOURCE_ID (43ea43a3-e432-815b-8346-000b55f0cda0) in the repository settings. Never add the token to a file or chat.
Run the Deploy Jekyll site to Pages workflow manually. On success check the live page. The workflow polls hourly; unchanged scheduled builds are skipped. If the API fails or only one secret is set, the currently deployed site remains intact. Without either secret, manual/push deployment renders the committed public seed.
Local generation: python3 manage_portfolio.py
