# Web Scraping Strategy (example rule file)

<!-- An example rules/*.md showing a tiered fallback ladder. Scrub the
     self-hosted gateway/host details to your own. See docs/01. -->

Follow the ladder in order; stop at the first tier that works. Don't reach for a
heavy renderer when a plain fetch would do, and don't give up after one failure.

## The ladder

1. **Web search** for finding URLs (a scraper can't search).
2. **Plain fetch** for content extraction — fast, no infrastructure dependency.
3. **Headless-browser render** (JS rendering) when the plain fetch returns an
   empty body, or for JS-heavy single-page apps.

## Routing shortcuts

- JS-heavy single-page apps: go straight to the headless renderer; the plain
  fetch returns an empty shell.
- A login wall or a "subscribe" stub is a stop, not a tier to climb. Tell the
  user the page needs their own access.

## After a failure

- Do NOT retry the same tier. Escalate to the next one.
- Do NOT tell the user "I can't access that page" before trying the headless
  tier.

## If the whole ladder fails

Check that any self-hosted scraping infrastructure is actually reachable before
concluding the page is unreachable. Then tell the user and suggest an
alternative (a browser tool, a manual copy), rather than silently failing.
