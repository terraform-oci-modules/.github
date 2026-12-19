---
version: 1
slug: "profile-readme-md"
primary_target: "profile/README.md"
related_targets: []
---

# Surface brief: organization profile page

Scope: profile/README.md on github.com/terraform-oci-modules, plus its graphics (logo, module icons, avatar, social cards).
Mode: persuade (visitor decides the modules are solid and maintained, then picks a module).
Audience and job: see PRODUCT.md. First action: pick a module.
Constraints: GitHub Markdown only (no CSS/JS); works in light and dark; art drawn in code, no AI images, no vendor marks; Tabler icons (MIT), all on the logo's crimson tile; scales to 30+ modules from modules.json with a generated module section.
Feels wrong: corporate/vendor-like, generic dev template, playful, busy. Replaces the container-yard world (user: "too busy", "start over").

## Direction contract

THESIS: The familiar GitHub org page done with care: a small mark, the name, one sentence, and the module list. It refuses decoration: no banner illustration, no badge rows, no marketing blocks.

OWN-WORLD: GitHub's own page chrome and type carry everything. The logo: a square letter O of eight module blocks (one ochre #e0a526) on a crimson #9e1b32 tile; every module icon is a Tabler glyph on the same crimson tile. Release badges in graphite. Nothing else is drawn.

STORY: The visitor reads the name and the one-line pitch, sees the module list grouped by kind with releases and registry links, picks a module and opens its repo; the usage block shows how small a working call is.

FIRST VIEWPORT: Centered mark (88px), org name as H1, the pitch, and a one-line jump row (Modules, Usage); the intro paragraph and the first kind's list start within the first screen on desktop.

FORM: The usual (canon), chosen in the safer re-roll round 1; seed:f6a6f667d2b5de7a. Craft bar: user delegated ("use your judgment"); the cited peers (terraform-aws-modules, Cloud Posse) were checked and rejected as bars (a political notice and a sales page).

FINISH: "unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance"
