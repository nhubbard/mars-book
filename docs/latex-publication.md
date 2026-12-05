# Native LaTeX publication

Native LaTeX is canonical. Edit ordinary input/include sequences directly; human passages may appear anywhere. Do not generate edited prose from JSON, Markdown, trainer definitions or exercise metadata, and never overwrite authored sources as a build side effect. Maintain one active source for each component. Keep historical draft builds distinct from current releases; preserve human passages and necessary evidence.

Keep diagrams, tables, equations, listings and screenshot callouts native to LaTeX. Raw PNG captures remain assets; SVGs are draft previews. Use semantic descriptions, meaningful captions, accessible structure and stable figure identifiers. Where practical, include tested assembly listings from canonical source files; clearly distinguish fragments and runnable programs.

Preserve existing typography and highlighting requirements unless the author approves a change: Minion Pro, Noto Sans Math, JetBrains Mono, disabled programming ligatures, and the verified IntelliJ-derived assembly highlighting pipeline. Do not distribute licensed fonts. Retain source hashes and bindings for highlighting exports and captured state. Use the pinned toolchain and current build entry points; consult the technical details below and `tools/book.py`. The entry points are `main.tex` and `lab-book.tex`, with shared native `includes/`.

Build both current books after affected shared changes, check references and glyphs, inspect rendered pages at intended size and in grayscale as appropriate, and verify tagged PDF accessibility with the existing automated checks. Human accessibility review remains distinct. Generated artifacts and auxiliary files belong in designated build locations, not manuscript trees.

## Fonts and compilation

The selected faces are **Minion Pro** for prose, **Noto Sans Math** for mathematics,
and **JetBrains Mono** for code. Minion Pro regular, italic, bold, and bold italic
are selected explicitly. MacTeX supplies the mono faces, including real italic and
bold italic faces. Programming ligatures are disabled. The initial Noto Sans Mono trial
was replaced because its missing italic face discarded IntelliJ styling. The build reads the locally
installed Minion Pro and Noto Sans Math OpenType files in `~/Library/Fonts`; set
`MARS_FONT_DIR` to another directory containing those files when necessary. No Minion
font binaries belong in either source repository. Minion Math 1.026 was tested locally:
its installed files lack an OpenType MATH table and fail the Unicode math test. The
author selected Noto Math instead. The installed Noto Sans Math passes that test.

Use MacTeX/TeX Live 2026 after its updates, LuaLaTeX, Python 3.11+, and Poppler. Create
an isolated minted helper environment once, or repeat the installation after modifying
the renderer package:

```sh
python3 -m venv build/latex-venv
build/latex-venv/bin/python -m pip install 'latexminted==0.7.0' 'Pygments==2.19.2' ./tools/pygments
python3 tools/book.py validate
python3 tools/book.py build
```

The default build compiles both current books: `build/main.pdf` and `build/lab-book.pdf`. Explicit `--entry main.tex` or `--entry lab-book.tex` builds that current book. The build uses ordinary
restricted shell escape for the pinned minted helper. It keeps TeX caches and auxiliary
files under `build/`, checks the selected math font, validates every assembly export,
invalidates highlighting caches when their inputs change, and repeats LuaLaTeX until
references stabilize. It rejects missing glyphs, content overflow, and deferred minted
placeholders. It never rewrites chapter or author files. The public CI validates the
native include graph and code exports without requiring the author's licensed fonts.

## IntelliJ highlighting and code text

Assembly blocks use native `minted` environments with the `mars-idea` lexer and the
`mars-idea-light` style. The [separate authoring plugin](../tools/authoring-plugin/README.md)
exports actual MARS lexer and semantic markup from IntelliJ platform fixtures. It records
the exact source hash, Unicode span offsets, color keys, light-scheme RGB values, font
attributes, IDE build, and MARS dependency digest. The Pygments bridge replays that export;
it has no independent assembly grammar or instruction list. A print-only contrast
normalization darkens the exported label blue and comment gray to at least 4.5:1 on
white. Other exported colors already meet that threshold and remain unchanged. Original
IDE values remain in the receipt; token roles and font styles are preserved. Literal output remains a
plain native text block. A changed assembly listing requires a fresh IntelliJ export.

Preserve source bytes and indentation. Do not enable math escapes,
TeX escapes, or code ligatures that change the meaning of a listing. Code must remain
extractable text rather than an image. Short chapter marks keep running headers within
the page; code labels reserve room for the opening lines of their listings.

## Native figures and accessibility

Diagram text, tables, equations, captions, and labels are native LaTeX/TikZ. Draft SVGs
remain package previews and are not compilation dependencies. IDE screenshots
must be original verified light-theme PNGs. See [capture-workflow.md](capture-workflow.md). Draw annotation rectangles and labels in
LaTeX/TikZ using the capture receipt; preserve the original pixels and dimensions.
Uncaptured recipes must be identified as pending, not actual observations.

The [LaTeX Tagging Project guidance](https://tagging-project.latex-project.org/documentation/usage-instructions)
informs the current LuaLaTeX configuration. `DocumentMetadata` precedes the document
class, enables tagging, declares English and PDF/UA-2 as a target, and requests structured
MathML. Figure alternatives and table header rows are explicit. Current tagged-table
support requires an actual table counter even for the imported captionless longtables;
the one-time Pandoc `none` sentinel was replaced accordingly.

The specimen was compiled, rendered, and checked for embedded fonts, headed table cells,
a figure alternative, mathematical structure, native code structure, and literal assembly
text extraction. These checks are evidence about specific features, **not PDF/UA
certification**. Full-book reading order, repeated table headers, links, visual layout,
screen-reader behavior, and an independent accessibility checker still require review.
