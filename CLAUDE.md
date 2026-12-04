# CLAUDE.md: guide for Claude sessions on this project

This file is read automatically at the start of every Claude session on this
repository. Keep it up to date when something important changes.

## The project

Website of the **Instituto de Estudios Avanzados de Montevideo (IEA Montevideo)**,
live at **https://ieamontevideo.org**. Bilingual: Spanish (default, `/`) and
English (`/en/`). Built with **Astro** (static), published by **GitHub Pages**
through GitHub Actions. Domain and email forwarding are at **Porkbun**.

The site owner is **not a programmer** and asked for a **learning journey**,
not just a product.

## How to work with the owner

- **Plain language.** Explain every technical word the first time it appears.
  Give click-by-click instructions for anything the owner must do in a browser.
  Short "mini-lessons" connecting each change to a general idea are welcome.
- **Every change is a proposal (pull request)**, never a direct push to `main`,
  except trivial documentation. One topic per proposal. Write the proposal
  description in plain English: what changes, what to check, how to approve.
- **Show before publishing.** For visual changes, build locally, take
  screenshots (computer and phone) and send them before opening the proposal.
- **Changes to the Institute's own texts** (Acerca, the program, the bios) are
  suggestions only: show before/after with reasons and wait for agreement.
- **Never invent facts** about the Institute, people, events or news. Missing
  content stays hidden or says "Próximamente" / "Coming soon" until the owner
  provides it.
- **Confidential matters stay out of GitHub entirely.** The repository is
  public, including proposal descriptions and commit messages. Never name
  prospective Council members or other unannounced people.
- **Spanish is Uruguayan** (Río de la Plata usage, voseo for direct address,
  e.g. "Recibí", "Suscribite"; job titles lower case in running text).
- Avoid merge conflicts: add CSS rules next to related rules, not at the end of
  `src/styles/global.css`, and avoid two open proposals touching the same lines.
- After the owner merges, check the "Publish website" run. If GitHub skipped
  it, run it with `gh workflow run deploy.yml --ref main` (it also runs every
  6 hours as a safety net). Remind the owner that browsers cache pages for up
  to 10 minutes (hard refresh, or a private window).

## Where things live

| What | Where |
|---|---|
| Menu words, buttons, homepage text, page addresses | `src/i18n/ui.ts` |
| Page texts (Markdown) | `src/content/pages/{es,en}/` |
| The five program sections (official text) | `src/content/program/{es,en}/` |
| Events | `src/content/events/` |
| Approved daily news | `src/data/news/YYYY-MM-DD.json` |
| Colours, fonts, spacing | `src/styles/global.css` |
| Show/hide whole sections | `src/config/visible.ts` |
| Photos / logo / icons | `src/assets/{photos,people,brand,icons}/` |
| News robot | `scripts/news/` (`config.json`, `prompts.ts`, `checks.ts`, `fetch.ts`, `run.ts`) |
| Robots (GitHub Actions) | `.github/workflows/deploy.yml`, `news.yml` |
| Learning notebook (stages, glossary) | `docs/learning-notebook.md` |

## The news robot: rules agreed with the owner

- Runs daily at 11:17 UTC (often delayed by GitHub), opens a proposal; the
  owner reviews and merges. It never publishes by itself.
- Reads **only each outlet's own short description** (feed teaser up to 600
  characters, and the page's meta/og description). Never article text.
  Items whose description only repeats the headline are excluded.
- Claude (`claude-opus-5-5`, server-side fallback on) selects by the five
  official program sections (read from `src/content/program/es/`) and writes
  1-2 sentence summaries in Uruguayan Spanish and English, each sentence with
  word-for-word supporting passages.
- Three checks, any failure drops the item (never "fix" it): passages appear
  word for word; numbers and names appear in the outlet's text (outlet name
  allowed); an independent second Claude call verifies each sentence.
- API key: GitHub secret `ANTHROPIC_API_KEY` (never ask the owner to share it).
  Prepaid credits, auto-reload off.

## Status (update when it changes)

Done: Stages 0-6 of the learning journey (setup, publishing, design, bilingual
pages, proposals, domain move to ieamontevideo.org, news robot live since
2 December 2026). Comunidad page with two directors and portraits; logo;
official program text; LinkedIn, YouTube and X links; info@ forwarding works.

Hidden until content exists (`src/config/visible.ts`): homepage "destacado"
row, journal cards on the homepage, newsletter band. Revista IdEA, Noticias
(until approved days exist) and Apoyar show "Próximamente".

Open / next:
- **Stage 7 "On your own"**: the owner makes a change end to end alone
  (suggested: an edit as a proposal, how to undo, where to look when things break).
- **Revista IdEA**: magazine with print and video; owner to decide type,
  frequency, languages, authors, editor, licence; then build issue/article
  structure (web + PDF), ISSN guidance.
- **Video**: YouTube channel @ieamontevideo exists; offered to edit short clips
  with ffmpeg (owner chooses cuts; subtitles ES/EN).
- **Images**: offered original line drawings for the five program sections in
  the style of the design mockup (show one sample first); photos for Eventos.
- **Stage 5 tidy-up** (owner, in browsers): tick "Enforce HTTPS" in Settings →
  Pages if not done; cancel Squarespace; delete the `verify.squarespace.com`
  CNAME in Porkbun; lock the domain in Porkbun.
- Check that the daily news runs every day (Actions → Daily news, event
  "schedule"); GitHub disables schedules after 60 days without repo activity.
- X account @ieamontevideo: owner is creating it; confirm the link works.

## Technical notes

- Node 22; `npm ci`; `npm run build`; preview with `npx astro preview`.
- Commit author "Claude", with the session attribution lines.
- The site base is `/` (custom domain). `site` is `https://ieamontevideo.org`.
