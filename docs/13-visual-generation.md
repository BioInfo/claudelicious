# 13. Visual generation

The harness can make its own pictures: logos, hero images, infographics, and diagrams, all generated from a text prompt by a skill. The [logo](../assets/) in this repo was made this way.

My skill wraps a Gemini image model. The same approach works with any image API.

---

## Use one skill for it

All image generation goes through one skill, so nobody writes a new `curl` each time. The skill knows:

- **Which model.** A fast one for drafts and a high-quality one for anything published. It defaults to the good one and drops to the fast one only when you say you're sketching.
- **How to route.** Through your gateway with its own virtual key, so image spend is tracked with everything else.
- **Where output lands.** A known assets directory, or the project's image folder.

When a model ID or a route changes, you fix it in one place.

---

## Generate in the background

Image calls take ten to ninety seconds. Start the job in the background and keep working:

```bash
<image-cli> "PROMPT" -m <quality-model> -o /path/to/out.png &
```

You'll go through a lot of versions of a logo. Running in the background lets you generate a batch at once. I wrote docs while the concepts for this repo's logo rendered.

---

## Writing the prompt

**Leave out text the page already has.** If the page supplies its own headline (a hero with a title over it, a doc with its own `H1`, a card with a caption), don't put a title, header band, or footer in the image. You get duplicated text and a cramped picture. Keep text that belongs in the scene, like a sign or a label on a device.

**Say what to avoid.** Image models drift toward clichés: glowing orbs for anything AI, neon gradients, 3D renders, generic robots. Naming those in the prompt ("flat vector, no glow, no 3D, no photorealism") does more than describing what you want. The prompts for this logo were mostly a list of what not to do.

---

## What it's good for

- Logos and brand marks
- Hero images for docs and web pages
- Infographics and schematic diagrams
- Slide decks with consistent branding

Use something else to edit or crop an existing image (I used ImageMagick for the square and transparent versions of this logo), to draw charts from data (a plotting library), or to take screenshots.

---

## If you share yours

Take out the gateway host, the virtual-key path, and your output directories.
