# Design rules for Navigating Seasons

What every page has in common. Read this before adding or changing anything people see, and
update it when Fran or Simone decide something new. The colours, sizes and spacing themselves are
in `assets/site.css`.

## Who it is for

People looking for a counsellor, sometimes on a hard day, and counsellors looking for a
supervisor. Some have sight loss. So the site is calm, plain and easy to read before anything else.

## Rules

- **Fran's words stay as she wrote them.** A design change never rewrites, shortens or removes
  text. If wording would work better another way, suggest it and wait for a yes.
- **One stylesheet.** Every rule is in `assets/site.css`. No `<style>` blocks on a page. Colours
  and fonts are used through their names there, such as `var(--ink)`, never typed as a code, so
  light and dark mode both work.
- **The same green opens every page.** The menu and the page title sit on one deep green field. The
  home page and the footer close on green too. Pale green and white are for reading.
- **The logo stays.** The compass and the name in its own lettering (`--font-logo`). Nothing else
  uses that lettering. Everything else is Commissioner.
- **A heading sits beside its own text** on a wide screen (`.part`: the `h2`, then `.part-body`).
  On a phone the text follows the heading.
- **No boxes round text.** Space and a thin line separate things. The pale box (`.crisis-banner`)
  is only for notices, and the pale panel only for the contact form.
- **Reuse before inventing.** Look for something on an existing page that does the job
  (`.page-head`, `.part`, `.rows`, `.grid-2`, `.list-grid`, `.btn-primary`, `.btn-quiet`) and use
  it. A page that needs something new gets it as a named class in the stylesheet.
- **Pictures belong at the top of a page**, in the green field, level with the text or filling the
  right-hand side edge to edge (`.has-picture`, `.has-portrait`). They never float halfway down.
- **One main button per screen.** Other links are quiet, underlined text.
- **Text is dark on light, or light on dark.** At least 4.5:1 contrast, and 3:1 for the edges of
  form boxes. Meaning never depends on colour alone.
- **Buttons and links in a menu are at least 44 pixels tall.** Keyboard focus is always visible.
- **Nothing moves by itself.** Any small movement stops when someone's device asks for less.
- **Photos of Fran are never recoloured or altered.** The `portrait-photo` class protects them.
  `fran-portrait.png` is a close crop of `image01.png`, because that file stops partway through her
  hair. If Fran finds the original photo, use that instead.
- **Season colours** (autumn, winter, spring, summer) belong to the Navigating Counselling
  articles only, and the season is always written in words too.

## Things that make a site look machine-made

Avoid these. Each one is fine only with a reason that belongs to this practice.

- a coloured line down the left side of a box
- rows of matching cards, or a box holding one lonely thing
- a row of small pills or tags
- a heading with some words in a second colour
- a pill or badge above a heading that repeats it
- decorative icons, gradients, glows and large soft shadows
- the same sentence or button twice on one screen
