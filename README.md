# AI uses Human Labour and Planetary Resources (AI-HL-PR)

**An open attribution icon and label for acknowledging the use of AI**

[![AI uses Human Labour and Planetary Resources](assets/badge.svg)](https://github.com/AI-HL-PR/label)
[![AI uses Human Labor and Planetary Resources](assets/badge-us.svg)](https://github.com/AI-HL-PR/label)

**[Make your label →](https://ai-hl-pr.github.io/label/generator/)** label, alt text, disclosure statement and metadata in one page.

![AI uses Human Labour and Planetary Resources](AI-HL-PR-D-web-strip.jpg)

---

## Why this label exists

In 2026 the European Commission released a set of icons for creators, publishers and other users of generative AI to mark whether content is fully AI-generated, partly AI-modified, or AI-assisted. The icons were designed to support Article (50) of the EU AI Act and to help people recognise artificially generated material, protect public trust and reduce misinformation ([European Commission, 2026](https://digital-strategy.ec.europa.eu/en/policies/eu-icons-labelling-ai-generated-content)).

But these icons and others like them stop short. They say nothing about the conditions required to generate this content.

AI is not immaterial. The use of every model, every query and every generative output rests on human labour and planetary resources:

- **Human labour.** Data workers label, annotate, rank and moderate the training data, often on low-paid and precarious platform work concentrated in the Global South. Writers, artists, researchers and ordinary internet users produced the text and images that models are trained on, usually without consent or payment. Engineers, technicians and warehouse, logistics and mining workers build and maintain the infrastructure.
- **Planetary resources.** Training and running models consumes electricity, and data centres draw on fresh water for cooling. The hardware depends on extracted minerals and on land, and it ends up as electronic waste. These costs fall unevenly across places and communities, including the places where hyperscale data centres are now being built.

## About this label

This alternative label (AI-HL-PR) moves attribution from the **artefact** to the **supply chain**. 

The language adapts a phrase from Kate Crawford and Vladen Joler's 2018 Atlas of AI project, which set out to create an anatomical map of "human labor, data and planetary resources used in AI-enabled applicances". AI-HL-PR turns this phrase into a visible, transparent labelling initiative. Saying "AI uses Human Labour and Planetary Resources" offers a small, visible way to recognise that a piece of work made with AI drew on other people's labour and on the planet's finite material resources.

## What the label does (and does not) claim

**It does:**

- tell readers that AI was used in producing the work;
- name the human and environmental inputs that AI use relies on;
- encourage honest, routine disclosure in academic, creative, educational and public-facing work;
- invite readers to ask what was involved, by whom, and at what cost.

**It does not:**

- quantify the energy, water, carbon or labour used by a particular piece of work;
- replace the official EU icons, and using it does not demonstrate compliance with Article 50 of the AI Act or the Commission's Code of Practice on marking and labelling AI-generated content. If you are under those obligations, use the official disclosures as well;
- imply that a work is low quality, dishonest or illegitimate.

## Variants

![Label variants](AI-HL-PR-variants-sheet.png)

| Variant | File | Description | Suggested use |
|---|---|---|---|
| **A. Icon + text** | [`AI-HL-PR-A-icon-text.png`](AI-HL-PR-A-icon-text.png) | Black cube with black text on a light background | Print, documents, slide footers |
| **B. Icon + banner** | [`AI-HL-PR-B-icon-banner.png`](AI-HL-PR-B-icon-banner.png) | Black cube with white text on a black bar | Web pages, README files, presentations |
| **C. Reversed icon + banner** | [`AI-HL-PR-C-reversed-banner.png`](AI-HL-PR-C-reversed-banner.png) | White cube in a black square with white text on a black bar | Small sizes, busy or image backgrounds |
| **D. Web strip** | [`AI-HL-PR-D-web-strip.jpg`](AI-HL-PR-D-web-strip.jpg) | Wide horizontal banner | Website headers or footers, email signatures, repository banners |
| **Icon (black)** | [`AI-HL-PR-icon-black.png`](AI-HL-PR-icon-black.png) | Black cube on its own | Compact mark |
| **Icon (reversed)** | [`AI-HL-PR-icon-reversed.png`](AI-HL-PR-icon-reversed.png) | White cube in a black square | Compact mark on dark or busy backgrounds |

### US spelling: "AI uses Human Labor and Planetary Resources"

Each variant also comes in US spelling. These are the same artwork with the "u" removed from "Labour", so the lettering, cube and proportions are identical. The icons carry no words and serve both.

| Variant | UK file | US file |
|---|---|---|
| **A. Icon + text** | [`AI-HL-PR-A-icon-text.png`](AI-HL-PR-A-icon-text.png) | [`AI-HL-PR-US-A-icon-text.png`](AI-HL-PR-US-A-icon-text.png) |
| **B. Icon + banner** | [`AI-HL-PR-B-icon-banner.png`](AI-HL-PR-B-icon-banner.png) | [`AI-HL-PR-US-B-icon-banner.png`](AI-HL-PR-US-B-icon-banner.png) |
| **C. Reversed icon + banner** | [`AI-HL-PR-C-reversed-banner.png`](AI-HL-PR-C-reversed-banner.png) | [`AI-HL-PR-US-C-reversed-banner.png`](AI-HL-PR-US-C-reversed-banner.png) |
| **D. Web strip** | [`AI-HL-PR-D-web-strip.jpg`](AI-HL-PR-D-web-strip.jpg) | [`AI-HL-PR-US-D-web-strip.jpg`](AI-HL-PR-US-D-web-strip.jpg) |

### Vector (SVG) versions

Every variant above, in both spellings, is in [`assets/`](assets/) as SVG, traced from these images: same shapes, same lettering, scalable to any size. File names follow the variant: `label-text`, `label-banner`, `label-banner-reversed`, `label-strip`, `icon-black`, `icon-reversed`, with `-us` for US spelling.

The two icon-only files can be used as compact marks, as long as the full label text appears nearby, for example in a caption, colophon or acknowledgements section.

## Tools

| Tool | What it does | Where |
|---|---|---|
| **Generator** | Choose how AI was involved and what it did; get the label, alt text, a disclosure statement, and ready-to-paste HTML, Markdown, LaTeX, WordPress, JSON-LD, C2PA and meta-tag snippets. Runs in the browser; nothing is sent anywhere. | [ai-hl-pr.github.io/label/generator](https://ai-hl-pr.github.io/label/generator/) · [`generator/`](generator/) |
| **Vector files** | SVG versions of every variant, in UK and US spelling, traced from the original artwork. | [`assets/`](assets/) |
| **README badge** | A shields.io-style badge for repositories and websites. | below |
| **LaTeX package** | `\usepackage{aihlpr}` (or `[us]`): the original artwork as vector PDF, a statement built from your settings, and the disclosure written into the PDF's metadata. | [`latex/`](latex/) |
| **WordPress plugin** | An "AI use" panel on posts and pages, an `[aihlpr]` shortcode, and JSON-LD in the page head. | [`wordpress/`](wordpress/) |
| **Metadata vocabulary** | The `aihlpr:` terms for JSON-LD, meta tags, C2PA Content Credentials and PDF metadata, so the disclosure survives copy-and-paste. | [`METADATA.md`](METADATA.md) |

### Badge

![AI uses Human Labour and Planetary Resources](assets/badge.svg) ![AI uses Human Labour and Planetary Resources](assets/badge-light.svg)

![AI uses Human Labor and Planetary Resources](assets/badge-us.svg) ![AI uses Human Labor and Planetary Resources](assets/badge-light-us.svg)

The badges use the label's own lettering and reversed icon, cut from variant B.

```markdown
[![AI uses Human Labour and Planetary Resources](https://ai-hl-pr.github.io/label/assets/badge.svg)](https://github.com/AI-HL-PR/label)
```

Swap `badge.svg` for `badge-light.svg`, `badge-us.svg` or `badge-light-us.svg`.

To rebuild the US images, the SVGs, the badges, the LaTeX PDFs, the generator and the plugin's copies from the original images: `python3 tools/build_assets.py` (needs `opencv-python-headless`, `potracer` and `rsvg-convert`).

## Using the label alongside the EU icons

AI-HL-PR is designed to sit **beside** the European Commission's icons, not to replace them. The EU icons say *what kind* of AI involvement there was. AI-HL-PR says *what that involvement drew on*. Together they give a fuller account.

For convenience, this repository includes the Commission's icons in PNG format, unaltered:

<p>
  <img src="LABEL_AI_black.png" alt="EU icon: AI" height="48">
  &nbsp;
  <img src="LABEL_AI%20GENERATED_black.png" alt="EU icon: AI generated" height="48">
  &nbsp;
  <img src="LABEL_AI%20MODIFIED_black.png" alt="EU icon: AI modified" height="48">
</p>

| Icon | Use when | Black | White | Black, 50% transparent | White, 50% transparent |
|---|---|---|---|---|---|
| **Basic icon** | AI was involved, or you are adding your own text label or a second layer of information | [PNG](LABEL_AI_black.png) | [PNG](LABEL_AI_white.png) | [PNG](LABEL_AI_black%20transparent.png) | [PNG](LABEL_AI_white%20transparent.png) |
| **Fully AI-generated** | The whole work was generated by AI, with no human-made elements beyond prompting | [PNG](LABEL_AI%20GENERATED_black.png) | [PNG](LABEL_AI%20GENERATED_white.png) | [PNG](LABEL_AI%20GENERATED_black%20transparent.png) | [PNG](LABEL_AI%20GENERATED_white%20transparent.png) |
| **Partially AI-modified** | Existing human-made work was partly altered with AI | [PNG](LABEL_AI%20MODIFIED_black.png) | [PNG](LABEL_AI%20MODIFIED_white.png) | [PNG](LABEL_AI%20MODIFIED_black%20transparent.png) | [PNG](LABEL_AI%20MODIFIED_white%20transparent.png) |

**These files still need adding.** The README links to them, but they are not yet in the repository. Download the Commission's PNG set from [its icons page](https://digital-strategy.ec.europa.eu/en/policies/eu-icons-labelling-ai-generated-content), unzip it into the root of the repository with the file names in the table, and run `python3 tools/build_assets.py`. The generator, the WordPress plugin and the LaTeX package then pick them up for EU mode.

Each icon comes in four colour versions, following the Commission's set. Use black on light backgrounds and white on dark ones. The 50% transparent versions are for placing over images or video.

These icons are the work of the European Commission, not of this project. The Commission makes them free for anyone to use and does not require attribution. Using them does not by itself show compliance with Article 50 of the AI Act, and using them as a non-signatory does not signal that you follow the Commission's Code of Practice. For the official files (including SVG) and guidance, see the [European Commission's page](https://digital-strategy.ec.europa.eu/en/policies/eu-icons-labelling-ai-generated-content).

### EU mode

The [generator](https://ai-hl-pr.github.io/label/generator/), the WordPress plugin (`eu="yes"`) and the LaTeX package (`eu=...`) have an EU mode. It puts the Commission's icon first, chosen to match how AI was involved, with the AI-HL-PR label beside it as the text label:

| How AI was involved | EU icon |
|---|---|
| AI-assisted | Basic icon ("AI") |
| Partly AI-modified | "AI modified" |
| Fully AI-generated | "AI generated" |

The Commission's guidance says to use the basic icon when a custom text label is implemented, and its user testing found the icons worked better with a text label beside them.

### Do I need to label under Article 50?

A short guide to the Commission's guidance, not legal advice. Article 50(4) asks *deployers* (people and organisations using AI in their work, not for personal use) to disclose two kinds of content:

- **Deepfakes**: image, audio or video that resembles real people, places, objects or events. Disclose clearly, at the latest when people first see or hear it. For evidently artistic, creative, satirical or fictional work, disclose in a way that doesn't spoil the work.
- **Text published to inform the public on matters of public interest.** Text is exempt if a person reviewed or edited it and takes editorial responsibility for publishing it. Spelling and grammar checks alone don't count.

Other work (code, data, teaching material, most academic writing that an author has reviewed) falls outside the labelling duty, so AI-HL-PR is a voluntary disclosure there. The generator includes a step-by-step checker. Read the Commission's [EU icons page](https://digital-strategy.ec.europa.eu/en/policies/eu-icons-labelling-ai-generated-content) and the [Code of Practice FAQ](https://digital-strategy.ec.europa.eu/en/faqs/code-practice-transparency-ai-generated-content) for the details.

**Example pairing:**

```html
<img src="LABEL_AI%20GENERATED_black.png" alt="AI generated" height="32">
<img src="AI-HL-PR-D-web-strip.jpg" alt="AI uses Human Labour and Planetary Resources" height="32">
```

## How to use it

Following the display and accessibility principles in the EU guidance:

1. **Make it visible early.** Place the label where readers will see it when they first meet the work: the title page, the header or footer of a web page, the first or last slide, or near the top of a README.
2. **Do not hide it.** Avoid placing it under overlays, in collapsed sections or in tiny print.
3. **Keep it with the work.** Embed it in the file or document so that it stays when the work is downloaded or shared.
4. **Pair the icon with words.** The EU's user testing found that icons worked better with a text label. Always use the full phrase or put it close by.
5. **Make it accessible.** Add alt text, for example:
   `alt="AI uses Human Labour and Planetary Resources: this work was produced with the use of AI"`
6. **Say more where you can.** A short statement adds a lot, for example: *"Drafted with the assistance of [tool/model]; edited and verified by the author."* Where possible, say which parts of the work involved AI.

### Markdown

```markdown
![AI uses Human Labour and Planetary Resources](AI-HL-PR-D-web-strip.jpg)
```

The [generator](https://ai-hl-pr.github.io/label/generator/) writes these snippets for you, with alt text and a statement that match your work.

### HTML

```html
<img src="AI-HL-PR-D-web-strip.jpg"
     alt="AI uses Human Labour and Planetary Resources: this work was produced with the use of AI"
     width="600">
```

### Suggested disclosure statement

> This work was produced with the use of AI. AI uses human labour, including the often invisible work of data annotators, content moderators and the creators of training data, and planetary resources, including energy, water, minerals and land. We acknowledge these contributions and costs.

## Further reading

- European Commission (2026). *EU icons for labelling AI-generated content*. https://digital-strategy.ec.europa.eu/en/policies/eu-icons-labelling-ai-generated-content
- Crawford, K. & Joler, V. (2018). *Anatomy of an AI System*. https://anatomyof.ai
- Crawford, K. (2021). *Atlas of AI: Power, Politics, and the Planetary Costs of Artificial Intelligence*. Yale University Press.
- International Energy Agency (2025). *Energy and AI*. https://www.iea.org/reports/energy-and-ai

## Licence

The icon and label are released under a [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) licence. You are free to use, share and adapt them. Please credit:

> *"AI uses Human Labour and Planetary Resources" label by Jamie Cross, University of Glasgow.*

The code in `generator/`, `latex/` and `tools/` is released under the [MIT licence](LICENSE-CODE). The WordPress plugin's code is GPL-2.0-or-later, as WordPress requires. The label artwork bundled with them stays CC BY 4.0. To cite the label, see [`CITATION.cff`](CITATION.cff).

This licence does not cover the `LABEL_AI…` files, which are the European Commission's icons and remain under the Commission's own terms. See [`LICENSE`](LICENSE) for details.

## Author

**Jamie Cross**, Professor of Social Anthropology, School of Social and Political Sciences, University of Glasgow
ORCID: [0000-0002-0721-0786](https://orcid.org/0000-0002-0721-0786)

Contributions, translations and suggested adaptations are welcome. Please open an issue or a pull request.
