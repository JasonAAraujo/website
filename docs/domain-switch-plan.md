# Moving the website to ideamontevideo.org

A checklist to tick off. Most steps happen in two places in your browser: **Porkbun**
(where both domain names are registered) and **GitHub** (where the site lives).
Button names may differ a little from what is written here; if something does not
match, stop and ask.

**The golden rule in Porkbun:** never delete records of type **MX** or **TXT** on
ieamontevideo.org. They make email work.

---

## Part 1: preparation (any day, nothing visible changes)

**Part 1 never uses Porkbun's "URL Forwarding" page.** Forwarding is for the *old* domain, on switch
day (step 7). On the new domain it would stop the site from ever appearing there.

### 1. Check the new domain in Porkbun
- [ ] Porkbun → **Domain Management**. Make sure **ideamontevideo.org** is there,
      with **auto-renew** on. Turn auto-renew on for **ieamontevideo.org** too.

### 2. Prove to GitHub that the new domain is yours
This stops anyone else from attaching it to their own site.
- [ ] GitHub → your picture (top right) → **Settings** → **Pages** (left menu) →
      **Add a domain** → type `ideamontevideo.org` → **Add domain**.
- [ ] GitHub shows a **TXT record**: a *name* (starting `_github-pages-challenge-`) and a
      *value*. Leave this tab open.
- [ ] In Porkbun, on **ideamontevideo.org** → **DNS**: add a record of type **TXT**,
      *Host* = the name GitHub gave (only the part before `.ideamontevideo.org`),
      *Answer* = the value. Save.
- [ ] Back on GitHub → **Verify**. If it says it cannot find it yet, wait 10 minutes and
      try again.

### 3. Email for the new domain
- [ ] Porkbun → **Domain Management** → the envelope icon on **ieamontevideo.org**: note
      where info@, jason@ and giucci@ are forwarded.
- [ ] The envelope icon on **ideamontevideo.org** → add the same three forwards.
      Porkbun adds the email records itself.
- [ ] Test: from a personal account, write to **info@ideamontevideo.org**,
      **jason@ideamontevideo.org** and **giucci@ideamontevideo.org**. All three should arrive.

Tell Claude when Part 1 is done.

---

## Part 2: switch day (about an hour; an evening or a weekend is best)

For a short while, the old address shows an error page and the new one may show a
security warning. Both clear up within this hour (rarely up to a day).

### 4. Point the new domain at GitHub
Until now ideamontevideo.org forwards visitors to the current site (Porkbun records with the answer
`uixie.porkbun.com`). Today it starts showing the site itself.
- [ ] Porkbun → **Details** under **ideamontevideo.org** → **URL Forwarding**: delete the forward
      listed there (trash bin). Then open **DNS**: the records with the answer `uixie.porkbun.com`
      (an **ALIAS** and a **CNAME** `*`) and the two **TXT** `_acme-challenge` should be gone; delete
      any that remain. Keep the TXT `_github-pages-challenge-…` and anything for email (MX, TXT with `spf`).
- [ ] **+ Add record**, five times (*Host* left empty means the bare name):

| Type | Host | Answer |
|---|---|---|
| A | *(empty)* | `185.199.108.153` |
| A | *(empty)* | `185.199.109.153` |
| A | *(empty)* | `185.199.110.153` |
| A | *(empty)* | `185.199.111.153` |
| CNAME | `www` | `jasonaaraujo.github.io` |

### 5. Tell the site its new address
- [ ] GitHub → **JasonAAraujo/website** → **Settings** → **Pages** → **Custom domain**:
      replace the text with `ideamontevideo.org` → **Save**. Wait for
      "DNS check successful".

### 6. Publish the site's new texts
- [ ] Open the draft proposal "Move the site to ideamontevideo.org" → **Ready for review**
      → **Merge pull request** → **Confirm**.
- [ ] Tell Claude, who checks that the "Publish website" run went through.

### 7. Make the old address forward to the new one
Porkbun → **ieamontevideo.org** → **DNS**:
- [ ] Delete **only** the four **A** records (`185.199.…`) and the **CNAME** `www`.
      **Not** MX, **not** TXT.
- [ ] Porkbun → **Domain Management** → **Details** under **ieamontevideo.org** (the *old* one, check
      that the form says `.ieamontevideo.org` next to the Hostname box) → **URL Forwarding** → **Add New**:
  - *Hostname:* leave empty
  - *Forward Traffic To:* `https://ideamontevideo.org`
  - *Use wildcard URL forwarding:* leave **ticked** (this also covers www)
  - **Toggle Advanced Settings**: choose **Permanent (301)** (Porkbun uses "302 / temporary"
    by default) and switch **on** the option to **include the path** → **Submit**

"Include path" means that ieamontevideo.org/acerca/ lands on ideamontevideo.org/acerca/,
not just the homepage.

### 8. Switch on the padlock
- [ ] GitHub → website → **Settings** → **Pages**: when the **Enforce HTTPS** box can be
      ticked (from a few minutes to an hour after step 5), tick it.

### 9. Test (in a private window, so the browser's memory does not fool you)
- [ ] https://ideamontevideo.org shows the site with the padlock
- [ ] https://www.ideamontevideo.org lands on ideamontevideo.org
- [ ] https://ieamontevideo.org lands on ideamontevideo.org
- [ ] https://ieamontevideo.org/acerca/ lands on **ideamontevideo.org/acerca/**
- [ ] An email to **info@ieamontevideo.org** (the old one) still arrives
- [ ] An email to **info@ideamontevideo.org** arrives

Porkbun's forwarding comes with its own padlock (the `_acme-challenge` records it creates are
its proof of ownership for that). If an old address still shows a security warning an hour
later, tell Claude.

---

## Part 3: afterwards (no hurry)

- [ ] **Profiles:** update the website field on LinkedIn, X and YouTube.
- [ ] **Email signatures and documents:** use the new addresses.
- [ ] **Handles @ieamontevideo** on X and YouTube: renaming is possible, but it frees the
      old name for anyone else to take. A separate decision; there is no hurry.
- [ ] *Optional:* Google Search Console → "Change of address", which tells Google
      directly (both domains must be added there first).
- [ ] **Keep renewing ieamontevideo.org** for several years, so old links never fall into
      someone else's hands.
