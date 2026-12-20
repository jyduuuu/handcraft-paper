# Palette and Semantic Roles

**Rose–Plum–Gold is an optional historical palette documented from personal paper figures, not the skill's default.** Start from the current project's accepted figures and semantic roles. Reuse this family only when that project already uses it or the user requests it and the mapping fits. The swatches below are references; they do not require pink, a fixed template, or monochrome.

The user's papers do not share one palette. ICBR's Figure 2 renderer uses a separate warm-paper system: scalar response `#2A3BCC`, shared/vector response `#DC4F1E`, and forecast `#8A2F7A`, with a darker `#B4360C` vermilion for text. The ICBR graphical-abstract code also contains a blue/vermilion pair (`#0072B2` / `#D55E00`) for its own composition. These are distinct, role-mapped project decisions; inspect the relevant [ICBR source and example](personal-paper-examples.md) before borrowing one. Do not merge them into a single author-wide palette.

In `scripts/figure_style.py`, an unset `DSH_PALETTE` selects `neutral` for the generic layout smoke test. This is a code-test fallback, not a project design recommendation. `light`, `mid`, and `deep` preserve historical Rose–Plum–Gold variants; the RoboSoft renderer selects `light` explicitly, while the ICBR renderer uses its own values. For a real figure, follow the current project's accepted palette or choose and set a palette deliberately.

## Example direction when this family fits

Build a bright, restrained rose-led family on a white ground, balanced by plum structure/reference marks and a warm gold stimulus/input accent. Aim for a figure that feels composed and comfortable: one dominant accent, quiet structural neutrals, deliberate whitespace, and enough contrast to survive final-size reading. The palette is a signature, not a license to colour every object; neutral space and uncoloured structure are part of the system.

## Reference range and variants

The bundled RoboSoft renderer explicitly selects the `light` variant; the shared `figure_style.py` also records `mid` and `deep`. ICBR Figure 2 uses the separate blue/vermilion/forecast values above, and the graphical abstract has its own blue/vermilion pair. These describe distinct historical decisions, not one palette applied across both papers. If a current project adopts Rose–Plum–Gold, choose a coherent variant for the related figures and inspect marks at their actual size.

| Role | Light (example) | Mid | Deep | Guidance |
|---|---|---|---|---|
| Primary result / endpoints | rose `#E27A9E`; stroke `#C2507C` | rose `#CA799A` | rose `#B73E70`; stroke `#B4577F` | Main observed result marks |
| Secondary/readout rose | `#F2B1C7`; edge `#D0698D` | `#E3B6CA`; edge `#BE7C9C` | `#D99AB3`; edge `#B4577F` | Pale fill always gets darker edge or non-colour cue |
| Pale rose accent | `#F4BFD0` | `#F0D2DE` | `#EBC3D2` | Broad fills only; not text or thin strokes |
| Stimulus / specific input | gold `#EDAF26`; line `#DB9A1D` | gold `#D4A239`; line `#B8862A` | gold `#D4A239`; line `#B8862A` | Project anchor: gold/yellow means stimulus/input |
| Structural/internal | plum `#6E5677` | plum `#5A4A66` | plum `#463B50` | Model structure and internal combinations |
| Forecast / prior-averaged | mulberry `#A8668F`; dark `#8A4E75` | `#9C537C`; dark `#7B3E61` | `#87385F`; dark `#6E2C4C` | Remains distinct from stimulus gold |
| Ordinary / reference fill | grey `#B9AEB7`; edge `#8A818A` | grey `#D0CBCF`; edge `#8F878F` | grey `#C9C5C8`; edge `#8F878F` | De-emphasized, not invisible |
| Light reference fill | `#DAD4D8`; edge `#A9A1A9` | `#DDD8DC`; edge `#A9A1A9` | `#DAD4D8`; edge `#A9A1A9` | Needs edge/shape redundancy |
| Signed negative role | `#4E4350` | `#413A43` | `#413A43` | Only within a labelled signed diverging scale |
| Text / axes | ink `#2E2531`; label `#49424B`; tick `#6B626D`; muted `#7D7280` | same shared neutrals | same shared neutrals | Keep text neutral and legible |

A local warm orange such as `#E8A13C` appeared in a specific three-response figure; it is not part of this historical example range.

## Colour logic

- Keep a colour's meaning stable across related panels. When a project uses Rose–Plum–Gold, its example mapping is rose for a result accent, plum for structure or measured contrast, and gold for stimulus/input when that role exists. In any project, assign colours from the evidence and reader task; never imply priority, order, or causality through hue without a scientific reason.
- Use colour sparingly. Let whitespace, neutral ink, line weight, marker shape, fill state, and direct labels do part of the work. Do not colour every object.
- Use a dark companion for pale fills. Pair warm accents with quiet cool or neutral structure so the page does not become visually loud.
- For ordered magnitude, use a sequential scale with a perceptually meaningful lightness progression. For signed values with a meaningful centre, use a diverging scale with a clear neutral midpoint. For unordered categories, use a small qualitative set; keep category colours balanced rather than implying rank.
- Keep treatment or method identity separate from evidence priority. Equal-status groups can use balanced extensions of the base family or restrained monochrome; make the primary estimate prominent through composition, not an arbitrary colour hierarchy.
- Use marker shape, fill state, line style, direct labels, or facets as redundant channels. Do not rely on hue alone.
- Keep neutral references visible enough to compare; neutral does not mean invisible.

## Palette reasoning

Use these practical checks when choosing any palette, including this historical family:

1. **Role:** what does the colour mean here, and does that meaning recur elsewhere?
2. **Lightness:** can the hierarchy still be read in grayscale and after downscaling?
3. **Harmony:** do the hues work together without competing with the primary answer? Prefer a restrained analogous, split-complementary, or neutral relationship over a decorative rainbow.
4. **Contrast:** do adjacent marks separate on the intended background at their actual size?
5. **Accessibility:** do shape, fill, line, and direct labels preserve the distinction under common colour-vision simulations and print?
6. **Medium:** will the selection survive white paper, projection, dark background, or the target export?

These are design questions, not universal numerical thresholds.

## Choosing and checking a palette

Start from the current paper's visual history, or choose hues by their scientific roles when there is no established palette. Keep Rose–Plum–Gold only when it fits that project; add or change a hue only when it marks a distinct role or resolves a real comparison need. Improve line weight, spacing, typography, and alignment where those address the main reading problem. Check contrast at final mark size, colour-vision separation and grayscale where relevant, and the meaning across the figure set. The swatch metric is a prompt to inspect marks, not a pass/fail certificate.

The current suite found soft rose versus neutral grey weak under some colour-vision simulations (deutan ΔE76 about 2.7). The documented solution is a deeper edge plus shape/fill redundancy, not a claim that the fills alone are universally distinguishable. Use `../scripts/check_palette.py` to inspect new candidates; `../scripts/palette_check.py` preserves the historical v4 candidate comparison. See the source repository’s `outputs/pastel_figure_suite/palette_checks.json` for recorded current-suite values.

## When another palette fits better

Use the project's established palette or the user's requested direction. Preserve clear semantic roles and non-colour encodings; run the checks relevant to the actual medium. Do not keep a token rose accent when it has no meaningful role.
