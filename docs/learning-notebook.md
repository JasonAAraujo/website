# Learning notebook

A record of what we learn while building the IdEA website.
Reread it any time. New terms are collected in the glossary at the end.

---

## Stage 0 — Setup

**A repository is a project binder that remembers everything.** Every time
something changes, GitHub saves a snapshot (a *commit*) with a short note:
what changed, who changed it and when. You can look at, or return to, any
earlier snapshot. Nothing is ever truly lost, so mistakes are not dangerous.

**Least privilege.** We gave Claude access to this one repository only, not
to everything in the account. Give each helper only the access its job needs.

---

## Stage 1 — Live on the internet

**A web page is a text file.** Open `src/pages/index.astro`. Strip away the
pointy brackets and you will find two lines of plain Spanish. The brackets
are *tags* that tell the browser what each piece is:

| Tag | Means |
|---|---|
| `<h1> … </h1>` | the main heading of the page |
| `<p> … </p>` | a paragraph |
| `<title> … </title>` | the name shown on the browser tab |

Tags come in pairs: an opening tag and a closing tag with a `/`.

**From files to a website, in three steps:**

1. **Files** live in the repository (`src/pages/index.astro` and friends).
2. **Build:** a tool called *Astro* turns our files into finished web pages.
   Later it will also stamp the same header and footer on every page, so we
   write them once instead of thirty times.
3. **Publish:** *GitHub Pages* puts the finished pages on the internet.

Steps 2 and 3 happen automatically. The instructions for that robot are in
`.github/workflows/deploy.yml`, written in plain English-like settings. Every
time a change reaches the main version of the project, the robot rebuilds and
republishes the site within a couple of minutes. You can watch it work on
the **Actions** tab of the repository.

**What the other files are for** (you never need to edit these):

| File | Purpose |
|---|---|
| `package.json` | the list of tools the project uses (here: Astro, at an exact version) |
| `package-lock.json` | the precise copy of every tool, so builds are identical every time |
| `astro.config.mjs` | the site's address and basic settings |
| `.gitignore` | files the binder should *not* keep (temporary build output) |

---

## Stage 2 — The look

**Content and appearance are kept apart.** The page file
(`src/pages/index.astro`) says *what* each piece is. The style file
(`src/styles/global.css`) says *how it looks*. The page only points to the
style file, with one line at the top:

```
import '../styles/global.css';
```

**CSS** is the language of the style file. A rule has two parts: *which
things* it applies to, then *what they look like*, between curly braces:

```
.section-label {
  font-size: 14px;
  color: var(--color-muted);
}
```

Read it as: "everything labelled `section-label` is 14 pixels tall and
uses the muted colour". In the page, a piece of text gets that label with
`class="section-label"`.

**Design tokens: one value, one place.** At the top of the style file, each
of the Institute's colours, fonts and sizes is given a *name*:

```
--color-ink: #111111;   /* main text: near-black */
```

The rest of the file only ever uses the name, `var(--color-ink)`, never
`#111111` itself. Change the value once at the top and every heading, link
and line that uses it changes on every page.

**Colours as codes.** `#111111` is a colour written as a code: the six
characters are three pairs giving the amount of red, green and blue, from
`00` (none) to `FF` (full). `#FFFFFF` is white, `#000000` is black, and
`#111111` is a black softened very slightly, which is easier on the eyes.

**Screens of every size.** Some rules only apply on narrow screens:

```
@media (max-width: 700px) { ... }
```

means "on screens up to 700 pixels wide, do this instead". That is how the
same page reflows for phones without a separate phone version.

---

## Stage 3 — Pages and two languages

**Write once, use everywhere: templates.** Every page shares the same
announcement bar, header and footer. Instead of copying them into thirty
pages, they live in one *template*, `src/layouts/Base.astro`. Each page
fills in only its middle part. The template marks that spot with `<slot />`,
like a picture frame with an empty space for the picture.

**Page text is written in Markdown.** Markdown is plain text with a few
simple signs. Every page's words are in a file under `src/content/`:

| You type | You get |
|---|---|
| A blank line between two blocks of text | two separate paragraphs |
| `[info@ieamontevideo.org](mailto:info@ieamontevideo.org)` | a link: the words in `[ ]`, the address in `( )` |
| `**important**` | **bold** |
| `*Revista IdEA*` | *italics* |
| `> Pendiente: ...` | a dashed box marking text still to be written |

**The top of each file: details between `---` lines.** For example:

```
---
key: about
label: acerca
title: Acerca del Instituto
description: One sentence shown in search engine results.
---
```

This block is called *frontmatter*. `title` and `label` appear on the page.
`key` pairs the Spanish file with its English twin, so the ES · EN switch
knows where to go. **Keep the `---` lines and the word before each colon
exactly as they are**; change only what comes after the colon. If a value
contains a colon itself, put it in "double quotes".

**Two languages: two folders.** Spanish texts live in `es/` folders and
English texts in `en/` folders. Spanish pages are at the main address
(`/acerca/`); English ones start with `/en/` (`/en/about/`).

**Where things live:**

| To change... | Edit... |
|---|---|
| the text of a page | `src/content/pages/es/` or `.../en/` |
| a program section | `src/content/program/es/` or `.../en/` |
| an event | `src/content/events/` (one file per event, both languages inside) |
| menu words, buttons, homepage text | `src/i18n/ui.ts` |
| page addresses | the `routes` list at the top of `src/i18n/ui.ts` |
| colours, fonts, spacing | `src/styles/global.css` |
| a wide photo under a page's title | add `photo:` and `photoAlt:` to the page's details; put the photo in `src/assets/photos/` |
| show or hide whole sections (Revista, Noticias, Apoyar, newsletter...) | `src/config/visible.ts`: change `false` to `true` |

**Pending text.** Wherever real content is still missing, there is either a
dashed "Pendiente" box or text in [square brackets], shown in grey. None of
these should remain when the site moves to ieamontevideo.org (Stage 5).

---

## Stage 4 — Proposals and approval

**Two ways to save a change:**

| Way | What happens | Use it for |
|---|---|---|
| Commit directly to `main` | The change goes live about a minute later | tiny, safe fixes (a typo) |
| Propose it (pull request) | Nothing goes live until someone approves | anything that deserves a second look, and the daily news |

**Branch:** a separate copy of the project where a change waits without
touching the live site. The live site is always built from `main`.

**Pull request (PR):** a request to bring a branch into `main`. It shows
exactly what would change and waits for approval. (The name means "please
*pull* my changes in".)

**Reading the changes ("Files changed" tab):**
- lines in **red**, starting with `-`, are being **removed**;
- lines in **green**, starting with `+`, are being **added**.

**Merge:** approving a pull request. The branch joins `main` and the
publishing robot updates the site. After merging, GitHub offers
**Delete branch**; it is safe to click, because the history stays in `main`.

**Asking for changes:** if something in a proposal is wrong, say so (to
Claude, or as a comment on the pull request). The same proposal is updated;
you do not need to start over.

**Our first two proposals:**
[#1](https://github.com/JasonAAraujo/website/pull/1) (Acerca) and
[#2](https://github.com/JasonAAraujo/website/pull/2) (Personas).

**More Markdown:**

| You type | You get |
|---|---|
| `## Guillermo Giucci` | a heading (with a black line above it on our site) |
| `**Director**` | **bold** |
| `![Retrato de Guillermo Giucci](../../../assets/people/guillermo-giucci.jpg)` | a photo; the words in `[ ]` describe it for blind visitors |

**Seeing an old version after a change?** Browsers keep saved copies of
pages for up to 10 minutes. The reliable check is the **Actions** tab: a
green tick means the change is published. To see it right away, do a hard
refresh (Mac: Cmd + Shift + R; Windows: Ctrl + F5) or open the site in a
private window.

---

## Stage 5 — Your address (ieamontevideo.org)

**DNS is the internet's address book.** People type a name
(ieamontevideo.org); computers need a number (the address of a server).
The company where the domain was bought (Porkbun) keeps the Institute's
entry. Each line in it is a *record*:

| Record | What it does | Ours |
|---|---|---|
| **A** | points the bare name to a server's number | 4 lines → GitHub (185.199.108–111.153) |
| **CNAME** | points a name to another name | `www` → jasonaaraujo.github.io |
| **MX** | says where email for the domain goes | Porkbun's forwarding (**never touch**) |
| **TXT** | a note others can check | email anti-spam (SPF), and GitHub's proof of ownership |

**What we did, in order:**
1. Proved to GitHub that we own the domain (a TXT record), so nobody else
   can attach it to their site.
2. Changed only the website records (A and www), leaving email alone.
3. Told the project its address (Settings → Pages → Custom domain).
4. Rebuilt the site for the new address (a proposal, merged last).
5. Waited for the change to spread, then switched on HTTPS (the padlock),
   so visitors' connections are encrypted.

**Changes take time to spread.** Each DNS record has a TTL ("time to
live", 600 seconds = 10 minutes for us): how long other computers may keep
the old answer. Some visitors see the old site for a while; that is normal.

**Email forwarding** (Porkbun): messages to info@, jason@ and giucci@ are
passed on to personal inboxes. To add an address: Porkbun → Domain
Management → the envelope icon on ieamontevideo.org → add a forward.
After any change, test by sending a message from another account.

### The second address (ideamontevideo.org)

With the rename to I*d*EA, the site moved to **ideamontevideo.org**. A website can
only live at one address on GitHub, so the old one became a **forward**: Porkbun
answers visits to ieamontevideo.org with "this page has moved permanently"
(a *301 redirect*) and sends the visitor to the same page on the new address.
Old links, bookmarks and search results keep working, and search engines learn
the new address. Email forwarding works per domain, so both info@ addresses
reach the same inbox. **Keep renewing both domains**: if the old one lapsed,
someone else could buy it and catch every old link.

**Our accounts, for the record:**

| | Address |
|---|---|
| Website | https://ideamontevideo.org (the old ieamontevideo.org forwards to it) |
| Domain and email forwarding | Porkbun |
| Code and publishing | github.com/JasonAAraujo/website |
| LinkedIn | linkedin.com/company/instituto-de-estudios-avanzados-de-montevideo |
| YouTube | youtube.com/@ieamontevideo (Brand Account) |
| X | x.com/ieamontevideo |

Each account should have **a second administrator**, so access never
depends on one person.

---

## Stage 6 — The news robot

**What it does, every morning at 8:17 (Montevideo):**

1. **Collects** headlines: Google News searches (Spanish and English) and
   the outlets' own feeds. The lists are in `scripts/news/config.json`.
2. **Removes duplicates**, and stories already shown in the last 7 days.
3. **Reads only the outlet's own short description**: the teaser in its
   feed (if it is short; a long one is article text and is ignored) and the
   description the article page gives search engines. Never the article.
4. **Claude selects and summarizes** (`scripts/news/prompts.ts`): only items
   that fit the program's five sections, read from the site's own program
   pages; 1-2 sentences per language; each sentence with the exact
   passages that support it.
5. **Three checks**; any failure drops the item, nothing is "fixed":
   - every supporting passage appears word for word in the outlet's text;
   - every number and name in the summary appears there too;
   - a second, separate Claude conversation checks each sentence again.
6. **Opens a proposal** with the day's items, their passages, and the list
   of what was dropped and why. Nothing is published until an editor merges.

**The daily routine for an editor:**
open the proposal → read each item and its "Supported by" passages →
merge to publish, or close to skip the day. To remove one item, ask for it
in the proposal, or edit the day's file in "Files changed".

**Where things are:**

| To change... | Edit... |
|---|---|
| search terms, outlets, limits | `scripts/news/config.json` |
| Claude's instructions | `scripts/news/prompts.ts` |
| the checks | `scripts/news/checks.ts` |
| the time it runs | `.github/workflows/news.yml` (the `cron` line, in UTC) |
| the day's items (before merging) | `src/data/news/YYYY-MM-DD.json` |

**The API key** lives only in GitHub (Settings → Secrets and variables →
Actions → `ANTHROPIC_API_KEY`). Nobody can read it back, not even you;
it can only be replaced. A monthly limit is set in console.anthropic.com.

**If a merged change does not appear on the site:** first check a private
window (the browser may show a saved copy). If it is still missing after 10
minutes, open Actions → "Publish website": if there is no run for your
merge, click "Run workflow". In any case the site republishes itself every
6 hours, so it always catches up.

**Running it by hand:** Actions tab → "Daily news" → "Run workflow".
Choose `collect-only` to test the sources without using Claude.

---

## Glossary

- **Repository (repo):** the project folder on GitHub, with its full history.
- **Commit:** one saved snapshot of changes, with a note describing them.
- **Main (branch):** the official version of the project; what is published.
- **Tag (HTML):** a label in angle brackets that marks part of a page, like `<p>`.
- **Build:** turning our source files into finished web pages.
- **GitHub Pages:** GitHub's free service that publishes a repository as a website.
- **Workflow / GitHub Actions:** a robot on GitHub that runs a list of steps
  automatically, for example "every time something changes, rebuild the site".
- **CSS:** the language that describes how a page looks (fonts, colours, spacing).
- **Class:** a label given to a piece of a page, e.g. `class="section-label"`,
  so a style rule can find it.
- **Design token:** a named value (a colour, a font, a size) defined once and
  reused everywhere.
- **Hex colour code:** a colour written as `#` plus six characters, e.g. `#111111`.
- **Responsive design:** one page that adapts its layout to any screen size.
- **Template (layout):** a shared frame (header, footer) that every page uses.
- **Markdown:** plain text with a few signs for links, bold and italics; easy to read even unformatted.
- **Frontmatter:** the details block between `---` lines at the top of a Markdown file.
- **Collection:** a folder of similar content files (pages, program sections, events).
- **URL / address:** where a page lives on the internet, e.g. `/en/about/`.
- **Branch:** a separate working copy of the project; the live site is built from `main`.
- **Pull request (PR):** a proposal to bring a branch's changes into `main`, waiting for approval.
- **Merge:** approving a pull request, so its changes join `main` and go live.
- **Diff:** the red/green view showing exactly what a change removes and adds.
- **Cache:** a saved copy of a page that a browser reuses for a while, so an update can take a few minutes to appear.
- **Alt text:** the short description of an image, read aloud by screen readers and shown if the image fails to load.
- **Domain:** the Institute's name on the internet, ieamontevideo.org.
- **DNS record:** one line in the domain's "address book" (A, CNAME, MX, TXT).
- **HTTPS:** an encrypted connection between visitor and site, shown by a padlock.
- **TTL:** how long other computers may remember an old DNS answer.
- **Email forwarding:** passing messages sent to one address on to another inbox.
- **RSS / feed:** a list of an outlet's latest articles that programs can read.
- **API:** a way for one program to use another service; here, Claude.
- **API key:** the password that lets the robot use Claude; kept as a secret.
- **Secret (GitHub):** a stored value the robot can use but nobody can read back.
- **Cron:** a schedule written as five numbers; `17 11 * * *` means 11:17 UTC every day.
