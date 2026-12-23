# CLAUDE.md: guide for Claude sessions on this project

This file is read automatically at the start of every Claude session on this
repository. Keep it up to date when something important changes.

## The project

Website of the **Instituto de Estudios Avanzados de Montevideo (IdEA)**,
live at **https://ideamontevideo.org** (the old address ieamontevideo.org forwards to it). Bilingual: Spanish (default, `/`) and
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
- **House style: the "d" of IdEA is italic** (Revista I*d*EA, Diálogos I*d*EA); upright inside italic
  text. On the site it is automatic at build time (`src/lib/idea-italic.mjs`, visible text only; tab
  titles and share details stay plain). Apply it by hand in images and documents.
- **Spanish is Uruguayan** (Río de la Plata usage, voseo for direct address,
  e.g. "Recibí", "Suscribite"; job titles lower case in running text).
- Avoid merge conflicts: add CSS rules next to related rules, not at the end of
  `src/styles/global.css`, and avoid two open proposals touching the same lines.
- **Before adding to an open proposal, check it is still open** (`gh api repos/JasonAAraujo/website/pulls/N
  --jq .merged`). The owner often merges quickly; changes pushed to an already-merged branch are
  lost to the site and need a new proposal. Start every new branch from the latest `origin/main`.
- **When a request is ambiguous, ask** (one short question with options) before building. Report
  interpretations you chose in the reply (e.g. "2008" read as "2028").
- **Judge visuals at the size visitors see them.** Drawings are shown about a third of their own size
  (760 px wide on computers): a movement or line that looks fine in the drawing can vanish on the
  page. To verify an animation, compare screenshots at two or more moments, not one.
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
| The logo (stacked IdEA, ink blue `#1C2B4A`) and favicons | `src/assets/brand/idea-*.svg`, `public/favicon*`; made by `scripts/brand/make-logo.py` then `favicons.mjs` (the old round seal `logo-iea*.png` is kept but no longer used) |
| Drawings (SVG) under page titles | `src/assets/illustrations/` (axes: `.../sections/<key>.svg`) |
| The programs that make the drawings | `scripts/illustrations/*.py` (see "Drawings" below) |
| Preview card when a page is shared | `public/og/iea-{es,en}.png`, made by `scripts/share/preview-images.mjs`; tags in `src/layouts/Base.astro` |
| Old addresses that forward to new ones | `redirects` in `astro.config.mjs` |
| News robot | `scripts/news/` (`config.json`, `prompts.ts`, `checks.ts`, `fetch.ts`, `run.ts`) |
| Robots (GitHub Actions) | `.github/workflows/deploy.yml`, `news.yml` |
| Learning notebook (stages, glossary) | `docs/learning-notebook.md` |

## Drawings: how they work

- Every page with a drawing under its title: homepage (Palacio Salvo, animated), Investigación
  (punched card), the five program axes, Revista IdEA, Eventos, Noticias, Acerca. Comunidad,
  Contacto and Apoyar have none yet. Style: light grid `#F4F4F0`, black lines of 2.2 / 1.2 / 0.6
  (in the 2100 × 900 drawings), dashes `4 8`, dotted `2 10` for the machine; shown 21:9.
- **Made by small programs**, not by hand: edit the program, run it, commit both. Each program's
  first lines say how to run it. `section-accents.py` adds the accents to the three fixed axis
  drawings (human, diversity, concepts.es); run `section-concepts-en.py` after it.
- **Languages:** a drawing with words has `name.es.svg` and `name.en.svg`; `Illustration.astro` and
  `SectionPage.astro` pick the page's language, else the shared `name.svg`. The punched card encodes
  its header in real punch-card code (IBM 029), so the English card's holes spell the English title.
- **One animated accent per drawing, agreed with the owner**: red `#C8102E` (Acerca: a green palm
  `#2E7D4F`). Mast light (homepage), red punch on the 8 of 2028 (card), red line that branches into
  three past the table, two going down (Revista), red seat passing round the table (Eventos), red dot
  carrying a passage to the summary (Noticias), palm that draws itself then sways (Acerca), flowing
  red line to the trusted source (axis 1), red dot along OBRA/WORK (axis 2), whole scale swinging
  once right to left so **the people win**, then rocking on their side; flowchart sign on the box
  (axis 3), red point orbiting the globe (axis 4), red dot between the profiles (axis 5).
- Every animation is slow and **still for visitors who ask for less motion**
  (`prefers-reduced-motion`). The accents' CSS lives inside each SVG; the homepage drawing's
  line-by-line animation uses the `ia-*` classes in `src/styles/global.css`.
- Homepage drawing: the crown of the Palacio Salvo in perspective, after the owner's reference
  photos; Acerca: the view from the Salvo as a line drawing (the photo file is kept, unused).

## The news robot: rules agreed with the owner

- Runs daily at 11:17 UTC (often delayed by GitHub), opens a proposal; the
  owner reviews and merges. It never publishes by itself.
- Reads **only each outlet's own short description** (feed teaser up to 600
  characters, and the page's meta/og description). Never article text.
  Items whose description only repeats the headline are excluded.
- Claude (`claude-opus-5-5`, server-side fallback on) selects by the five
  official program axes (read from `src/content/program/es/`, so it follows any change to them;
  keys: `digital`, `concepts`, `ethics`, `diversity`, `human`) and writes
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
LinkedIn, YouTube and X links; info@ forwarding works.

December 2026 (proposals #34-#58):
- **Program revised** from the owner's guiding document *IEAM 2027-2028* (#43): the Presentación and
  closing sections were unchanged; the five axes are now 1 Vida digital, 2 Conceptos y experiencias,
  3 Ética, 4 Diversidad cultural y relaciones globales, 5 ¿Qué significa ser humano…?  Spanish word
  for word from the document; English translated by Claude for the owner's review. Old axis
  addresses forward to the closest new page; news days published before the change show their
  tags under the closest new axis (`NewsList.astro`).
- **Homepage:** shorter opening ("Pensar los problemas de nuestro tiempo." + "Una comunidad
  internacional de investigación."); title on one line on computers, two balanced lines on phones.
- **Drawings** everywhere (see "Drawings" above), page drawings and the Acerca drawing as wide as
  the text (760 px) on computers.
- **Eventos is empty**: the only event (November 2024) was removed at the owner's request (#47);
  do not mention it again. The page shows its "no events yet" message.
- **Preview card** for shared links (#58).
- **Central question** (owner's request, Dec 2026): axis 5 "¿Qué significa ser humano…?" leads the
  program as the *pregunta central* (`central: true` in its file; `ProgramSections.astro` shows it
  first and larger, the other four below as "Ejes del programa", still numbered 1-4). The header no
  longer shows "Montevideo · Los Ángeles"; the footer still does.

Hidden until content exists (`src/config/visible.ts`): homepage "destacado"
row, journal cards on the homepage, newsletter band. Revista IdEA and Apoyar
show "Próximamente".

Open / next:
- **Suggested, not yet done:** a "page not found" page in the site's style; a sitemap for search
  engines; drawings (with accents) for Comunidad, Contacto and Apoyar.
- **Podcast:** the owner plans a pilot episode, recorded remotely; nothing built yet.
- **Stage 7 "On your own"**: the owner makes a change end to end alone
  (suggested: an edit as a proposal, how to undo, where to look when things break).
- **Revista IdEA**: magazine with print and video; owner to decide type,
  frequency, languages, authors, editor, licence; then build issue/article
  structure (web + PDF), ISSN guidance.
- **Apoyar**: owner to say how people can support the Institute.
- **Video**: YouTube channel @ieamontevideo exists; offered to edit short clips
  with ffmpeg (owner chooses cuts; subtitles ES/EN).
- **Stage 5 tidy-up** (owner, in browsers): tick "Enforce HTTPS" in Settings →
  Pages if not done; cancel Squarespace; delete the `verify.squarespace.com`
  CNAME in Porkbun; lock the domain in Porkbun.
- Check that the daily news runs every day (Actions → Daily news, event
  "schedule"); GitHub disables schedules after 60 days without repo activity.

## Technical notes

- Node 22; `npm ci`; `npm run build`; preview with `npx astro preview`.
- Commit author "Claude", with the session attribution lines.
- The site base is `/` (custom domain). `site` is `https://ideamontevideo.org`. The old domain
  ieamontevideo.org forwards to it (Porkbun URL forwarding); its email forwarding still works. Keep
  renewing both domains. X and YouTube are still @ieamontevideo.
- Screenshots and the preview images use the pre-installed Playwright: load it with `require`
  (`createRequire` in `.mjs` files), as `import` does not find the global install.
- The session's clone fetches only `main`: after pushing a new branch, add
  `git config --add remote.origin.fetch +refs/heads/<branch>:refs/remotes/origin/<branch>` and
  fetch it, or a stop-hook reports the branch as unpushed. `__pycache__/` is ignored.
