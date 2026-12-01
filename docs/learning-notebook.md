# Learning notebook

A record of what we learn while building the IEA Montevideo website.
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

## Glossary

- **Repository (repo):** the project folder on GitHub, with its full history.
- **Commit:** one saved snapshot of changes, with a note describing them.
- **Main (branch):** the official version of the project; what is published.
- **Tag (HTML):** a label in angle brackets that marks part of a page, like `<p>`.
- **Build:** turning our source files into finished web pages.
- **GitHub Pages:** GitHub's free service that publishes a repository as a website.
- **Workflow / GitHub Actions:** a robot on GitHub that runs a list of steps
  automatically, for example "every time something changes, rebuild the site".
