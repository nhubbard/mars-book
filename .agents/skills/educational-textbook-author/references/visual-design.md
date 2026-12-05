# Instructional visuals and LaTeX

Use visuals to communicate relationships that prose alone makes difficult: before/after state, data movement, spatial layout, bit fields, branching, call stacks, timing, dependencies, or transformations. Do not add decorative diagrams or figures to satisfy a quota.

For each figure, decide what question the learner should answer by looking at it. Show the relevant values, labels, units, direction, and execution boundary. Explain it in the surrounding prose and use the caption to highlight a relationship, not merely name the figure. Prefer small concrete examples to diagrams of an entire complex system. Use consistent notation and accessible contrast; do not encode meaning in color alone. Ensure readability in grayscale and at printed size.

## LaTeX workflow

Inspect the existing document class, style packages, bibliography, listing setup, figure conventions, and build process. Extend reusable macros or environments where they eliminate duplication or improve pedagogy. TikZ is suitable for exact schematic diagrams; tables and aligned equations may be better for traces. Use side-by-side code only when readable at the target width; stack the examples otherwise. Do not introduce unnecessary dependencies or redesign the entire book for a local edit.

Useful reusable patterns: key idea, architecture note, misconception, prediction, worked example, source/target translation, register trace, memory map, control-flow graph, stack-frame diagram, and lane diagram. These are patterns, not mandatory boxes; avoid distracting visual clutter.

For software workflows, obtain real screenshots of the supported version where possible, annotate only relevant controls, and verify the steps against the actual interface. Never fabricate a screenshot or claim a mockup is real. If capture is unavailable, use a clearly labeled schematic and state the missing verification.

Compile using the project's actual build. Inspect representative rendered pages and every materially changed figure/listing when feasible. Check clipped labels, overfull boxes, split code, tiny text, captions, broken cross-references, and reading order. A successful compilation is not evidence of a successful visual design. Report what was rendered and inspected.
