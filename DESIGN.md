---
name: terraform-oci-modules
description: The familiar GitHub organization page done with care, one crimson banner, a short intro and plain module lists.
colors:
  crimson: "#9e1b32"
  ochre-accent: "#e0a526"
  stencil-light: "#f4f2ec"
  card-paper: "#ffffff"
  card-ink: "#1f2328"
  card-muted: "#59636e"
  card-rule: "#d1d9e0"
typography:
  banner-line:
    fontFamily: "Barlow"
    fontSize: "52px"
    fontWeight: 700
    letterSpacing: "-0.01em"
  card-title:
    fontFamily: "Barlow"
    fontSize: "84px"
    fontWeight: 700
    letterSpacing: "-0.01em"
  card-body:
    fontFamily: "Barlow"
    fontSize: "36px"
    fontWeight: 500
    lineHeight: "48px"
  card-footer:
    fontFamily: "Barlow"
    fontSize: "26px"
    fontWeight: 500
rounded:
  banner: "16px"
  banner-tile: "13px"
  tile: "14px"
  block: "2px"
spacing:
  banner-margin: "64px"
  banner-tile-pitch: "76px"
  card-margin: "96px"
components:
  banner:
    backgroundColor: "{colors.crimson}"
    textColor: "{colors.stencil-light}"
    typography: "{typography.banner-line}"
    rounded: "{rounded.banner}"
    width: "1280px"
    height: "260px"
  banner-icon:
    rounded: "{rounded.banner-tile}"
    size: "60px"
  mark:
    backgroundColor: "{colors.crimson}"
    rounded: "{rounded.tile}"
  icon-tile:
    backgroundColor: "{colors.crimson}"
    rounded: "{rounded.tile}"
  social-card:
    backgroundColor: "{colors.card-paper}"
    textColor: "{colors.card-ink}"
    width: "1280px"
    height: "640px"
---

# Design System: terraform-oci-modules

## Overview

**Creative North Star: "The Usual, Done With Care"**

The organization page is plain GitHub Markdown. GitHub's org header already shows the avatar and the name, so the README does not repeat them: it opens with one crimson banner, then a short intro, then the module lists, a usage HCL block and a small disclaimer. GitHub's own chrome, type and colors carry everything below the banner. Every graphic is generated in code by `tools/generate.py` from `modules.json`; there is no animation and no marketing block.

**Key Characteristics:**
- One banner, then GitHub-native Markdown; no custom CSS is possible and none is imitated.
- Module lists are plain text: no icons, chips or badges on the page.
- One family: the logo, the banner and every icon tile share the same crimson ground.
- Every graphic drawn in code; Tabler icons (MIT) are the only third-party art.

## Colors

One crimson, one ochre accent; everything else on the page is GitHub's own color.

### Primary
- **Crimson** (#9e1b32): the banner, the logo tile and every module icon tile. A cool blue-red, chosen to stay distinct from Oracle's warm orange-red.
- **Ochre** (#e0a526): the top-right block of the logo, nothing else.

### Neutral
- **Stencil Light** (#f4f2ec): banner text and glyphs, the logo's blocks, the Tabler strokes on icon tiles.
- **Banner tile wash**: white at 14% opacity behind each banner glyph.
- **Card Ink / Muted / Rule** (#1f2328, #59636e, #d1d9e0) on white: social cards only, matching GitHub's light text colors.

### Named Rules
**The One Family Rule.** Every drawn ground is crimson with #f4f2ec strokes and text; module kinds are headings in `modules.json`, never colors, and a new kind adds no new color.

**The Logo Owns Ochre Rule.** #e0a526 is the logo's top-right block and appears nowhere else.

## Typography

**Page type:** GitHub's own system stack, unstyled. Hierarchy comes from Markdown (H2 sections, H3 kinds, bold repo links, `<sub>` disclaimer).

**Drawn type:** Barlow 500 and 700 (SIL OFL, `tools/fonts/`), converted to outlines inside generated SVGs, used only on the banner and social cards.

### Hierarchy (drawn)
- **Banner line** (700, up to 52px fit-to-width, -0.01em): "Terraform and OpenTofu modules for OCI".
- **Card title** (700, 84px fit-to-width, -0.01em): repo name.
- **Card body** (500, 36px, 48px leading, wrapped): module description in muted ink.
- **Card footer** (500, 26px): `terraform-oci-modules · Terraform & OpenTofu · Oracle Cloud Infrastructure`.

## Layout

Page: GitHub's single column. The banner is the first line, shown at width 100% with alt text carrying the full pitch. Then the intro paragraphs, `## Modules` with a `###` heading per kind and a plain list (bold linked repo name, colon, description), `## Usage`, and the disclaimer under a rule. The module section between `<!-- modules:start -->` and `<!-- modules:end -->` is generated.

Banner (1280x260): 64px left margin; the line's baseline at y 104; module icons in a row from x 64, y 150, one per module in `modules.json` order, 76px pitch.

Social card (1280x640): 96px margins; logo 104px at top-left, crimson module tile 112px at top-right; title baseline 360, description from 430, a 2px rule at y 524, footer at 572.

## Elevation & Depth

Flat. No shadows or gradients; the banner's translucent icon tiles are the only layering.

## Shapes

Rounded squares throughout at about the same proportion: tile corners 14/64 of the side (rx 14 at 64, 24 at 112), banner icon tiles rx 13 at 60, the banner itself rx 16. Logo blocks are 10 units on a 12-unit grid (x/y 15, 27, 39) with rx 2; the O is square blocks, never a ring. The avatar is the mark at 512 with square corners, because GitHub crops it to a circle. Icons are Tabler outline glyphs at stroke 2, round caps and joins.

## Components

- **Banner** (`assets/banner.svg`): the one image on the page. Crimson band, the one line in #f4f2ec, and a row of 60px tiles (white at 14%) each holding a 34px Tabler glyph in #f4f2ec. It carries its own ground, so it reads in light and dark.
- **Module list**: per kind, `- **[terraform-oci-name](repo url)**: description`. Generated, never hand-edited.
- **Mark** (`assets/logo.svg`, `assets/avatar.svg/png`): crimson tile, eight #f4f2ec blocks forming a square letter O, the top-right block ochre. Used as the org avatar and on social cards, not in the README.
- **Icon tile** (`assets/icons/*.svg`): 64-unit crimson tile with its Tabler glyph in #f4f2ec; used on social cards.
- **Social card** (`assets/social/*.svg` and PNG): white ground, crimson logo, crimson module tile, repo name, description, rule, footer line.

## Do's and Don'ts

### Do:
- **Do** add modules and kinds through `modules.json` and regenerate; commit `assets/`, `profile/README.md` and `modules.json` together.
- **Do** keep page text in GitHub's own type and colors so light and dark both work.
- **Do** take new icons from Tabler (MIT), unmodified, into `tools/third_party/tabler-icons/`.

### Don't:
- **Don't** use more than one banner, and don't add illustrations, animation, badge rows, chips, icons in the lists or marketing blocks.
- **Don't** repeat the avatar or the org name in the README; GitHub's header shows both.
- **Don't** use Barlow outside the banner and social cards, and never as live page text.
- **Don't** use Oracle or HashiCorp logos, icons, fonts or brand colors, and no AI-generated imagery.
- **Don't** give module kinds their own colors, or use crimson or ochre for page text or rules.
