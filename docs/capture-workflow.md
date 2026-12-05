# IDE capture procedure

Use a dedicated test instance, IntelliJ Light and a light editor scheme, pinned IDE/MARS versions, English locale and recipe-defined viewport and fonts. Read upstream AGENTS.md before upstream work. Before every upstream sandbox launch run the actual Gradle clean cleanSandbox runIde tasks. Do not replace these with an assumed equivalent without author authorization.

Open only the correct fixture. Run or debug to the recipe boundary; account for source versus machine steps. Assert source identity, expected machine state, console output and light theme as applicable. Wait for ready UI state. A failed assertion blocks publication. Capture real raw PNGs; retain coordinates from actual UI element bounds, semantic descriptions, and receipts. Preserve package/version, source and PNG hashes, IDE/MARS revision, viewport, locale and captured assertions where the current workflow supports them. Render callouts in native LaTeX. Review final print size and grayscale, and avoid personal paths, credentials and unrelated UI.

On a HiDPI display, save the native-resolution screenshot variant and convert UI bounds from logical coordinates to PNG pixels. Record the measured scale and native PNG dimensions in the receipt. Reject captures whose pixel scale is inconsistent with the viewport; do not enlarge a lower-resolution bitmap after capture.

Never invent screenshots, coordinates, observed values or completed receipts. Synthetic conceptual diagrams are useful but must not be presented as actual IDE screenshots. The technical contract below and the authoring plugin README govern actual capture recipes; historical capture milestones remain in Git. Do not append individual capture milestones to this policy.

## Receipt and annotation interface

The implemented renderer takes an actual PNG plus a JSON receipt. Required fields are
figure, theme, assertionsPassed, pngSha256, viewport, and callouts. Each callout contains
a label and box with x, y, width, and height in PNG pixel coordinates. The full capture
driver should additionally record package version, upstream commit, IDE build, fixture
hash, captured state, resolved assertions, locale, scale, and capture-driver revision.
The renderer checks the image digest, dimensions, light-theme attestation, and box bounds.
It cannot itself prove that the driver observed the right machine state or theme.

```sh
python3 tools/annotate.py raw.png receipt.json figures/f03-before-add.svg
```

It embeds the original image in SVG, adds numbered boxes, and places explanations in a
white legend margin. Numbering makes the annotations usable in grayscale. It escapes
labels and rejects out-of-bounds callouts. Unit tests use a synthetic image only to
exercise this renderer; that test image is never a lesson screenshot.

Mark a capture verified only after checking its state and reviewing the rendered result.
Add the receipt path and generated artifact to the figure plan. The package validator
requires both for a verified figure. Uncaptured figures remain planned and appear as
explicit placeholders in the book. The SVG is a Markdown preview. The print build must use the original PNG with native
LaTeX/TikZ callouts, captions, and alternatives; see [latex-publication.md](latex-publication.md).


## Native multi-view receipts

A version-two `native-composite` receipt distinguishes the rendered LaTeX preview
from its original raw captures. Each part points to an unchanged PNG and its own
native capture receipt. Panels identify a part, one asserted callout and an integer
pixel crop that must contain that entire callout. All parts must share source,
checkpoint, IDE and plugin provenance; their readiness checks must pass. Export
validation checks raw and preview digests, native annotation bytes, path containment
and crop bounds. The package exporter relocates image references without composing
or rewriting native book prose. A changed native composition requires renewed review
and updated approval metadata. This gate complements visual review; it cannot
independently establish the truth of an observed UI state or PDF/UA conformance.

Version-three `native-comparison` receipts are also validated by `tools/course.py`; consult that implementation and existing receipts for exact fields. Editor and Run capture modes require their own assertions and cannot substitute for Debug evidence. Native print annotation is maintained directly in `includes/figures/`; the retired `annotate_tex.py` command is historical. The [authoring plugin README](../tools/authoring-plugin/README.md) documents the current launch and capture-plan interface.

## Rejecting unusable desktop captures

Lesson, Debug and presentation capture paths now inspect the actual photograph
before writing a successful receipt. A uniformly gray screen can accompany a
valid Swing model when macOS denies recording; model visibility and theme alone
are not sufficient evidence. The guard requires a light background and visible
foreground contrast and records its sampled counts. It rejects uniform gray,
black and white images. Specific bitmap and tool plans still verify their actual
rendered values independently, and final visual review remains necessary.

Native lesson captures retain visible text alongside the unmodified PNG and
coordinate receipt. This helps distinguish a missing lesson transition from a
wrong active editor or a desktop permission prompt. Keep failed or interrupted
attempts separate from accepted captures; do not treat a model-only receipt as a
usable photograph. Ask the author to handle operating-system permission choices.
