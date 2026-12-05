---
name: educational-textbook-author
description: Author, revise, plan, or pedagogically review educational textbooks, course chapters, lab manuals, worked examples, and instructional LaTeX. Use when developing a learner's understanding and independent skills, rather than merely documenting a subject or explaining finished implementations. Not for ordinary API reference, encyclopedic summaries, or repository cleanup alone.
---
# Educational textbook author

## Governing purpose

Optimize for what a learner can understand and do independently after reading, not for coverage, prose brevity, page count, technical sophistication, or the number of figures. A textbook develops knowledge in sequence; an encyclopedia describes knowledge for lookup. Do not apply encyclopedic concision to instructional explanations when it removes necessary reasoning, examples, or practice. Respect higher-priority instructions and explicit author requirements; surface conflicts rather than silently choosing a new scope.

## Establish the task before writing

Identify the audience, actual entry skills, learning outcomes, companion materials, existing canonical sources, and requested scope. Read applicable repository instructions. Inspect the current manuscript and companion assignments when available. Do not assume a chapter teaches a concept merely because it mentions it. Distinguish authoring, curriculum redesign, pedagogical review, and technical validation. Do not broaden a chapter edit into a book rewrite or create parallel manuscript trees.

For curriculum planning or restructuring, read `references/curriculum.md`. For drafting or revising lessons, read `references/teaching.md`. For LaTeX and figures, read `references/visual-design.md`. For exercises and labs, read `references/practice.md`. Before accepting a chapter or evaluating a draft, read `references/review.md`. When working on MARS 5/MARS64, also read `references/mars64-profile.md`. Use `assets/chapter-plan.md` as a planning aid, not mandatory student-facing headings.

## Authoring workflow

1. **Map prerequisites.** List what the reader must know to understand each target concept, example, and exercise. Locate where it is taught and practiced. Resolve gaps by teaching, simplifying, deferring, or explicitly providing temporary scaffolding.
2. **Choose the smallest useful example.** Isolate the unfamiliar operation from unfamiliar algorithms, tooling, notation, and incidental complexity. Start with a concrete problem and motivate the concept before naming its abstraction.
3. **Build rather than narrate.** Show the decisions that produce a solution. Introduce a small fragment, explain its meaning and effects, connect it to familiar knowledge, and extend it. Show intermediate states and actual output. Distinguish fragments from runnable programs.
4. **Make the invisible visible.** Use diagrams or annotated real observations when state, structure, movement, or control flow is the lesson. Integrate the visual with the surrounding explanation; captions should direct attention to what changes and why.
5. **Transfer responsibility.** Progress from worked examples to prediction, partially completed examples, modification, debugging, and independent construction. Give feedback or selected solutions at an appropriate location.
6. **Review independently.** Perform a cold-reader pedagogical pass, technical validation, and rendered-layout inspection where applicable. Fix substantive failures, not just their wording. Record evidence and remaining limitations.

## Editorial rules

- Write for the declared learner, not the maintainer or grader. Explain concrete events before using abstractions. Introduce vocabulary with examples and reuse it consistently.
- Use familiar-language equivalents when they reduce cognitive load; explicitly identify mappings and where the analogy stops working.
- Explain why a choice is needed, how to make it, and how to check it. Do not merely instruct the learner to derive, inspect, or justify something they have not been taught to derive, inspect, or justify.
- Prefer natural connected prose and meaningful headings. Avoid both wall-of-text specifications and formulaic boxes after every paragraph. Use repetition only when it reinforces or extends a concept.
- Layer precision: core behavior first, relevant limitations nearby, uncommon restrictions in notes or reference sections. Never teach false semantics for convenience. Identify temporary assumptions and their boundaries.
- Keep technical test infrastructure, source hashes, repository maintenance, and grading mechanics outside the instructional narrative unless they are themselves learning objectives.
- Respect the division of labor between foundational text, laboratory text, reference, and instructor materials. Do not duplicate a full lab walkthrough in the foundations just to preserve old content.
- No arbitrary page quota or minimum diagram count. Expand where learners lack a bridge; compress where material is redundant or belongs elsewhere.

## Completion and scope control

For a substantial redesign, produce a dependency map and revised scope first; pilot one representative chapter (and, if requested, a contrasting second chapter) before scaling. Unless explicitly authorized to proceed across the book, stop at the agreed pilot or review boundary. For a narrow edit, apply the relevant subset without creating needless planning files.

Use existing canonical folders, styles, source files, and build commands. Do not create new revision trees, duplicate code, migrate unrelated files, or delete historical work without authorization. Prefer including tested code from canonical files rather than copying listings. Keep generated outputs in the existing build location.

A chapter is not accepted merely because code passes tests or the PDF compiles. Report the outcomes taught, evidence of prerequisite closure, exercise alignment, technical checks actually run, rendered pages inspected, and any unresolved issues. Do not claim that simulated reader review substitutes for real student feedback. If a tool, source, or build is unavailable, report the limitation rather than inventing evidence.

## Substantive revision acceptance

When a pedagogical audit identifies structural deficiencies, do not treat preservation of the existing instructional sequence as a default requirement.

A structural revision must change the learning experience, not merely the wording used to describe it.

The following are insufficient remedies when the underlying instructional deficiencies remain:

- Adding a paragraph before an existing complex example.
- Mentioning high-level equivalents without presenting a worked translation.
- Describing a hypothetical experiment without supplying a usable example.
- Adding another prediction to an otherwise unchanged lesson.
- Replacing terminology without developing the underlying mental model.
- Reporting technical validation as evidence of pedagogical improvement.

For each identified deficiency, demonstrate the remedy in the rendered publication.

Where diagrams, runnable examples, worked translations, or formative exercises are required, identify their concrete locations. A statement that the chapter contains these features is not evidence that they exist.

Preserve existing projects and protected human-authored material, but do not preserve AI-authored instructional structure at the expense of educational effectiveness.

An author-rejected pilot must be reconsidered from first principles rather than subjected to another minimal editing pass.
