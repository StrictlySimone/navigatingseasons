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
- **Reuse before inventing.** Look for something on an existing page that does the job (`.card`,
  `.callout`, `.btn-primary`, `.btn-quiet`, `.kicker`, `.crisis-banner`) and use it. A page that
  needs something new gets it as a named class in the stylesheet.
- **Pictures line up with the text beside them.** On a wide screen a picture starts level with the
  first line of its text and ends at the right edge of the page. It never floats halfway down.
  On a phone it lines up with the left edge of the text.
- **One main button per screen.** Other links are quiet, underlined text.
- **Text is dark on light, or light on dark.** At least 4.5:1 contrast, and 3:1 for the edges of
  form boxes. Meaning never depends on colour alone.
- **Buttons and links in a menu are at least 44 pixels tall.** Keyboard focus is always visible.
- **Nothing moves by itself.** Any small movement stops when someone's device asks for less.
- **Photos of Fran are never recoloured or altered.** The `portrait-photo` class protects them.
  `fran-portrait.png` is a close crop of `image01.png`, because that file stops partway through her
  hair. If Fran finds the original photo, use that instead.
- **Keep Fran's look:** cream and sage green, the compass logo, Lora for headings and Karla for
  reading. A bold dark green version with different lettering was tried in December 2026 and turned
  down, because the original is cleaner and more professional. Improve it in small steps.
- **Season colours** (autumn, winter, spring, summer) belong to the Navigating Counselling
  articles only, and the season is always written in words too.

- **Easy to read with low vision comes first:** text contrast of at least 7:1, 18px for reading, links
  underlined, and nothing lost at 200% text or 400% zoom.
- **Nothing is smaller than 16px**, including the menu, buttons, form boxes, tables and footer.
- **Header on wide screens:** the logo, Contact and the light or dark button on the first row, and every
  page link on the second. They don't all fit on one row at a readable size.
- **Highlights stick out.** When something has a coloured background to show where you are, the
  background goes past the words, and the words stay in line with the ones above and below.
- **Lists of facts** (qualifications, reasons to come to counselling) have a line above each one, with no
  boxes or dots (`.list-grid`).

## Things that make a site look machine-made

Avoid these. Each one is fine only with a reason that belongs to this practice.

- a coloured line down the left side of a box
- a row of matching cards when a short list would do
- a heading with some words in a second colour
- a pill or badge above a heading that repeats it
- decorative icons, gradients, glows and large soft shadows
- the same sentence or button twice on one screen
- small buttons or tags for things that matter, or a box holding one lonely thing
