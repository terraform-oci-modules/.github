---
name: terraform-oci-modules
description: The familiar GitHub organization page done with care, a small mark, the name, one sentence and the module list.
colors:
  crimson: "#9e1b32"
  ochre-accent: "#e0a526"
  stencil-light: "#f4f2ec"
  graphite-badge: "#48505a"
  card-paper: "#ffffff"
  card-ink: "#1f2328"
  card-muted: "#59636e"
  card-rule: "#d1d9e0"
typography:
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
  chip-label:
    fontFamily: "Barlow"
    fontSize: "17px"
    fontWeight: 700
rounded:
  tile: "14px"
  block: "2px"
  chip: "10px"
spacing:
  card-margin: "96px"
  chip-padding: "16px"
components:
  mark:
    backgroundColor: "{colors.crimson}"
    rounded: "{rounded.tile}"
    size: "88px"
  icon-tile:
    backgroundColor: "{colors.crimson}"
    rounded: "{rounded.tile}"
    size: "20px"
  module-chip:
    backgroundColor: "{colors.crimson}"
    textColor: "{colors.stencil-light}"
    typography: "{typography.chip-label}"
    rounded: "{rounded.chip}"
    padding: "{spacing.chip-padding}"
    height: "40px"
  release-badge:
    backgroundColor: "{colors.graphite-badge}"
  social-card:
    backgroundColor: "{colors.card-paper}"
    textColor: "{colors.card-ink}"
    width: "1280px"
    height: "640px"
---

# Design System: terraform-oci-modules

## Overview

**Creative North Star: "The Usual, Done With Care"**

The organization page is plain GitHub Markdown. GitHub's own chrome, type and colors carry the page; the project draws only four things: one mark, one module chip and one small icon tile per module, and the social preview cards. Everything is generated in code by `tools/generate.py` from `modules.json`. There is no banner, no illustration, no animation and no marketing block.

The page reads top to bottom: centered mark, the org name as H1, a one-line pitch, a jump row (Modules, Usage), a short intro, the generated module section (a heading per kind with that kind's linked chips, then one fold-out with the details), a usage HCL block, then a small disclaimer.

**Key Characteristics:**
- GitHub-native layout and type; no custom CSS is possible and none is imitated.
- One mark: a square letter O of eight blocks on a crimson tile, the top-right block ochre.
- One family: every module chip and icon tile has the same crimson ground; kinds are only headings.
- Every graphic drawn in code; Tabler icons (MIT) are the only third-party art.

## Colors

One crimson, one ochre accent, and graphite; everything else on the page is GitHub's own color.

### Primary
- **Crimson** (#9e1b32): the logo tile, every module chip and every module icon tile, on the page and on social cards. A cool blue-red, chosen to stay distinct from Oracle's warm orange-red.
- **Ochre** (#e0a526): the top-right block of the logo, nothing else.

### Neutral
- **Stencil Light** (#f4f2ec): the logo's blocks, the Tabler strokes on chips and tiles, and chip labels.
- **Graphite** (#48505a): shields.io release badges (`?label=&color=48505a`).
- **Card Ink / Muted / Rule** (#1f2328, #59636e, #d1d9e0) on white: social cards only, matching GitHub's light text colors.

### Named Rules
**The One Family Rule.** Every chip and tile is crimson with #f4f2ec strokes and labels; module kinds are headings in `modules.json`, never colors, and a new kind adds no new color.

**The Logo Owns Ochre Rule.** #e0a526 is the logo's top-right block and appears nowhere else.

## Typography

**Page type:** GitHub's own system stack, unstyled. Hierarchy comes from Markdown (H1 name, H2 sections, H3 kinds above the chips, H4 kinds inside the fold-out, bold repo links, `<sub>` disclaimer).

**Drawn type:** Barlow 500 and 700 (SIL OFL, `tools/fonts/`), converted to outlines inside generated SVGs, used only on module chips and social cards.

- **Chip label** (700, 17px, #f4f2ec): the short module name, such as `vcn`.

### Hierarchy (social cards)
- **Title** (700, 84px fit-to-width, -0.01em): repo name.
- **Body** (500, 36px, 48px leading, wrapped): module description in muted ink.
- **Footer** (500, 26px): `terraform-oci-modules · Terraform & OpenTofu · Oracle Cloud Infrastructure`.

## Layout

Page: GitHub's single column. The head block (mark 88px, H1, pitch, jump row) is centered with `align="center"`; everything after is left-aligned Markdown. The module section has a `###` heading per kind, then a paragraph of that kind's chips, each linked to its repo and shown at height 40. Below all kinds sits one `<details>` fold-out, "What each module manages, its latest release and registry status", holding a `####` list per kind. Fold-out entries are list items: 20px icon tile and release badge (both `align="absmiddle"`), bold repo link, `· Registry` link or `· GitHub only for now`, then a hard line break and the one-line description.

Social card (1280x640): 96px margins; logo 104px at top-left, crimson module tile 112px at top-right; title baseline 360, description from 430, a 2px rule at y 524, footer at 572.

## Elevation & Depth

Flat. No shadows, gradients or layering anywhere.

## Shapes

Rounded squares throughout, all at the same proportion: tokens are given at the 64px master, so tile corners are 14/64 of the side (rx 14 at 64, 24 at 112); logo blocks are 10 units on a 12-unit grid (x/y 15, 27, 39) with rx 2. The O is square blocks, never a ring. Module chips are rounded rectangles in the same family (height 40, rx 10). The avatar is the mark at 512 with square corners, because GitHub crops it to a circle. Icons are Tabler outline glyphs at stroke 2, round caps and joins, scaled to 36/64 of the tile.

## Components

- **Mark** (`assets/logo.svg`): crimson tile, eight #f4f2ec blocks forming a square letter O, the top-right block ochre. Shown at 88px with empty alt, since the H1 names the org.
- **Icon tile** (`assets/icons/*.svg`): 64-unit crimson tile with its Tabler glyph in #f4f2ec, shown at 20px inline, empty alt.
- **Module chip** (`assets/chips/*.svg`): the primary way to pick a module. Crimson rounded rectangle, height 40, rx 10; width is 16 + 22 (icon) + 10 + name + 16; 22px Tabler icon at x 14, y 9 and the short name in Barlow 700 17px at x 46, both #f4f2ec. It carries its own ground, so it reads in light and dark. Linked to the repo; alt text is the full repo name; width follows the name.
- **Release badge**: shields.io `github/v/release`, empty label, graphite, `align="absmiddle"`; alt text names the repo.
- **Details fold-out**: one `<details>` under the chips; per-kind `####` lists with icon tile, repo link, badge, Registry link or "GitHub only for now", and the description.
- **Module section**: generated between `<!-- modules:start -->` and `<!-- modules:end -->`; never hand-edited.
- **Social card** (`assets/social/*.svg` and PNG): white ground, crimson logo, crimson module tile, repo name, description, rule, footer line.

## Do's and Don'ts

### Do:
- **Do** add modules and kinds through `modules.json` and regenerate; commit `assets/`, `profile/README.md` and `modules.json` together.
- **Do** keep page text in GitHub's own type and colors so light and dark both work.
- **Do** take new icons from Tabler (MIT), unmodified, into `tools/third_party/tabler-icons/`.

### Don't:
- **Don't** add a banner, hero illustration, animation, badge row or marketing block.
- **Don't** use Barlow outside module chips and social cards, and never as live page text.
- **Don't** use Oracle or HashiCorp logos, icons, fonts or brand colors, and no AI-generated imagery.
- **Don't** give module kinds their own colors, or use crimson or ochre for text or rules.
