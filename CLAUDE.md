# Notes for Claude Code

Simone and Fran both edit this site with Claude Code. Read `README.md` for
how the site is built and `HANDOVER.md` for how content changes are made
(adding articles in particular). Fran isn't a developer: explain changes in
plain words.

## Every time something is added or changed

Fran should never have to ask for any of this. Do it as part of the job, whatever she asks for,
then tell her in one or two plain sentences what you did.

1. **Design.** Read `DESIGN.md` first and follow it. Reuse what other pages already have.
2. **Words.** Use Fran's text as she gave it. Suggest changes separately, and wait for a yes.
3. **Search engines.** On the page: its own title and description, canonical address, `og:*` and
   `twitter:*` tags, one `<h1>`, headings in order, and structured data (JSON-LD) that matches
   what the page says. Details are under "SEO basics on every page".
4. **AI tools.** Update `llms.txt` if the page is new or its facts changed.
5. **Sitemap.** Run `python3 scripts/check_site.py --fix`. It adds new pages and updates dates.
6. **Links.** A new page needs a way in: a link from the page people would look on first. Ask
   before adding it to the main menu.
7. **Look at it.** Open every changed page at 320, 390, 768 and 1280 pixels wide, in light and
   dark mode. Nothing cut off, nothing overlapping, no sideways scrolling, and pictures level with
   their text. The `run-navigatingseasons` skill does this.
8. **Accessibility.** `alt` text on pictures, everything works with the keyboard, and text stays
   readable when zoomed to 200%.
9. **Run the three checks** in the next section and fix what they report.
10. **Show Fran before it goes live.** Pushing to `main` publishes the site. Describe the change
    and wait for her yes.

## Design polish: check every time

Simone asked for these on all her websites (1 Jan 2027) and should not have to ask again. Check them whenever a page changes, and say in plain words what changed and where to look.

1. Few alignment lines: things that nearly line up should line up.
2. Title, description and a sharing picture on every page.
3. Videos and animations at 24 frames a second or more.
4. Shades of one colour share the same hue.
5. Button words on one line where they fit, and evenly split where they don't.
6. Gradients fade gently, with no visible edge.
7. Zeros in code have a slash, so they don't look like the letter O.
8. Overlapping shapes fade as one group.
9. Highlights stick out past the words, and the words stay in line.
10. Colours, fonts and sizes come from the site's own set.
11. The keyboard focus ring is always there, and nothing cuts it off.
12. Nothing scrolls sideways.
13. No thin or small text.
14. Anything urgent says so in words, never by colour alone.
15. Full-height areas use `svh`, so a phone's address bar doesn't cover them.
16. Shadows on a colour are tinted with it, never plain black.
17. Opening quote marks on big text hang in the margin.

Fix what breaks one of these. Don't redesign what already passes. The site's own rules win over this list.

## Before every commit

Run:

```bash
python3 scripts/check_site.py --fix
```

This updates the `<lastmod>` dates in `sitemap.xml` for any page you
changed, and adds new pages to it. It also checks that every public page is
in `llms.txt`, that articles have structured data, and that seasonal
notices have sensible dates. Also run `python3 scripts/check_head.py`, which checks titles, descriptions, canonical URLs, one `<h1>` per page, `alt` text, links and the sitemap, and `python3 scripts/check_design.py`, which checks that every page shares the same design, menu and footer and that the colours stay readable. Fix anything they report, then commit
`sitemap.xml` with the change. The same checks run on GitHub
(`.github/workflows/check-site.yml`) after every push.

## Keep llms.txt in step with the site

`llms.txt` is the summary AI tools (ChatGPT, Claude, Perplexity and others)
read about the practice. When you add a page, add a line for it under
`## Pages`. When a page's purpose, fees, specialisms, availability or
closure dates change, update the matching line or note. Keep it factual
and in the same style.

## New articles

Follow the steps in `HANDOVER.md`, and also:

- Copy the `application/ld+json` Article block from
  `navigating-counselling-autumn-2026.html` into the new page's `<head>`.
  Update `headline`, `description`, `url`, `mainEntityOfPage` and
  `datePublished`/`dateModified` (the day it's published).
  When an article's text is later edited, update its `dateModified`.
- Every article links to `crisis-support.html` if it touches on distress.

## Seasonal notices (Christmas closure and similar)

Time-limited notices are written into the page with `hidden`,
`data-show-from` and `data-show-until` (YYYY-MM-DD, inclusive), for example:

```html
<aside class="crisis-banner seasonal-notice" data-show-from="2026-11-16" data-show-until="2027-01-03" hidden>
	<strong>Christmas and New Year</strong>
	...
</aside>
```

`assets/site.js` shows them only between those dates, so they switch on
and off without anyone editing the page. Don't guess dates: confirm closure
dates with Fran or Simone. When dates change, update every page carrying
the notice (contact, services-and-fees, crisis-support) and the matching
note in `llms.txt`.

## Seasonal reminders

`.github/seasonal-calendar.json` lists the dates the site prepares for
(Bonfire Night, Christmas, the next seasonal article and so on). Every
Monday, `.github/workflows/seasonal-reminders.yml` opens a GitHub issue,
labelled `seasonal-reminder`, for each event coming up, with ideas and a
checklist. If you're asked to work on one, read that issue's checklist.
To add or change an event, edit the JSON (the `_about` field explains the
format), then check the result with
`python3 scripts/seasonal_reminders.py --dry-run --date YYYY-MM-DD`.

Seasonal writing is Fran's voice: draft only when asked, and use her text
as supplied when she gives it. Keep the tone supportive rather than salesy,
and stick to what she actually offers: online and telephone counselling,
ages 16+, UK-wide.

## SEO basics on every page

`scripts/check_site.py` covers the sitemap, `llms.txt`, article structured data and seasonal dates. These page-level basics are not automated, so check them by eye whenever you add or edit a page:

- **Domain:** every absolute URL (canonical, `og:url`, `og:image`, JSON-LD, sitemap, `robots.txt`, `llms.txt`) uses `https://navigatingseasons.co.uk`, matching `CNAME`. Do not switch to `www`.
- **`<head>`:** a unique `<title>` and meta description, a canonical URL, `og:*` and `twitter:*` tags, and no robots tag on public pages (index is the default). `404.html` and `thank-you.html` carry `noindex` and stay out of the sitemap.
- **Content:** one `<h1>` per page, headings in order, descriptive `alt` text on content images (empty `alt` on decorative ones), and descriptive link text.
- **JSON-LD** matches the visible page, with ISO 8601 dates.
- **`robots.txt`** keeps pointing at `https://navigatingseasons.co.uk/sitemap.xml`.
- **Repo-only files** (`CLAUDE.md`, `HANDOVER.md`, `README.md`, `scripts/`, `.github/`, skills folders) must not be published. List them in `_config.yml` `exclude`.
- **Only say what is true today:** do not mention social accounts, services, availability or fees that Fran has not confirmed.

## Facts not to change without checking

Crisis helpline numbers and hours, BACP/accreditation details, fees and the
cancellation policy, and the privacy policy wording (see `README.md`).

<!-- antislop:start -->
## antislop
For UI, copy, people, mobile layout, or code comments work, read the core (`.claude/skills/antislop/SKILL.md`; the skills call it `antislop.md`) and then the skill for the task:
- UI / visual: `.claude/skills/antislop-ui/SKILL.md`
- Copy & text: `.claude/skills/antislop-copywriting/SKILL.md`
- People: `.claude/skills/antislop-human/SKILL.md`
- Mobile / responsive: `.claude/skills/antislop-layoutmobile/SKILL.md`
- Code comments: `.claude/skills/antislop-code/SKILL.md`
Before starting, follow the core's "Two Usage Modes" section in strict order: explicit session instruction first, then global preference, then ask. A session instruction always wins. For a resolved mode, say `antislop active: <mode> (session override).` or `antislop active: <mode> (global preference).` once before presenting findings or making edits, using the actual mode and source. Acknowledging the user's request without naming the source does not replace this notice.
Only an explicit choice of antislop during or after selects a session mode. A request to review, audit, or avoid file edits does not select a mode; read the global preference in that case. Another skill's mode does not select antislop's mode.
If the mode is unresolved, ask during/after and end the response; wait for the answer before any UI review, planning, or concept. For read-only tasks, put the active-mode notice only at the start of the final answer, never in progress messages. For editing tasks, announce before the first edit and omit it from the final answer.
Fran's writing is used as she supplies it: antislop-copywriting checks text Claude drafts, and only suggests changes to Fran's text, never rewrites it unasked.
Installed from github.com/miqdadbadjuber/anti-slop, release 3.2.21 (see `.claude/skills/antislop/VERSION`). To update, replace the six folders with ones from a newer release, all together.
<!-- antislop:end -->
