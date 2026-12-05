# Curriculum redesign proposal

Status: proposed, pending audit of both books and interactive lessons. The current publication retains 27 paired chapters and labs, 36 native lessons and 35 exercise packages; `lessons/index.json` maps units to written labs. Do not treat the candidate progression as an approved chapter sequence.

## Division of responsibility

The foundational book teaches reusable assembly concepts. The lab book teaches the mathematics, domain models, algorithms, application-specific contracts, guided investigations and independent assignments. The interactive lessons provide actual execution, feedback and practice. Cross-reference concepts rather than duplicate long explanations. Preserve all existing project subjects and identifiers; placement and chapter numbering may change after author approval.

## Candidate prerequisite progression

1. Machine organization, registers, instruction execution, MARS setup and debugging.
2. Register arithmetic, operands, binary and hexadecimal, signedness, widths, overflow, logical operations and shifts.
3. Console services, data declarations, byte-addressed memory, pointers, loads/stores, endianness.
4. Comparisons, branches, conditionals, loops, arrays, strings and basic data layout.
5. Calls and returns, preservation, stack frames, nested calls, recursion, structures and multidimensional arrays.
6. Reusable interfaces, bounds, error handling, file I/O, arithmetic precision and relevant additional scalar operations.
7. Measurement, cache concepts and introductory MSA lane operations, as required by the labs.

Treat floating point, dynamic allocation and other topics as candidates; include them when justified by course objectives or actual lab prerequisites. Verify supported instructions and services before authoring examples.

## Audit and mapping

Inventory all 35 original projects from the historical roadmap (see [documentation guide](README.md)) and actual package manifests. For each lab identify its stable ID, entry skills, new domain concepts, learning objectives, guided activities, independent task and assessment evidence. Map entry skills to foundational lessons by stable references. Map many-to-many, not by chapter number. Verify every required skill is taught and practiced before it is required; elective labs must not silently become prerequisites. Preserve current executable audit behavior until replacement checks are reviewed and implemented; do not simply disable a failing check.

Use the historical `revised-learning-outcomes.md` and `revised-curriculum-audit.md` (see [documentation guide](README.md)) as baseline evidence, not immutable design constraints. Test candidate lessons against actual student tasks. Keep LaTeX include order authoritative for publication composition; a curriculum index is not a prose generator.

## Pilot acceptance

Select a representative foundations chapter (register arithmetic is a strong candidate) and a second concept involving memory or control flow. Verify runnable examples and diagram states, inspect rendered pages, and apply the skill's rubric. Obtain author approval before broad manuscript rewrites. Invite representative learner evaluation when available; report it as outstanding until performed.

## End-to-end rewrite plan

This is the working plan for the two native books, not approval of a new syllabus or permission to edit passages outside an agreed pilot. Keep the 27 paired chapter and lab numbers until the author accepts a different composition. Work in `main.tex`, `lab-book.tex` and their native `includes/` sources; lesson metadata never generates book prose. Preserve human-authored passages unless their edit is explicitly authorized, and record substantial AI edits and review status in Git commits. Use existing Git history for baselines and evidence rather than creating a parallel manuscript or milestone directory.

### 1. Audit the current learning path

Inventory the 27 foundation/lab pairs, companion includes, 36 native lessons, 35 exercise packages and private assessment companions. For each stable ID, record the intended independent outcome; entry skills; new domain concepts; guided and independent activities; actual behavior contract; and the sections where every prerequisite is explained, practiced and later used. A mention or glossary entry does not count as teaching. Classify existing material as retain, simplify, move, split or remove as redundant, preserving its useful content. Check current manifests and executable contracts rather than treating the historical roadmap or chapter number as authority.

Use a concept ledger with columns for prerequisite, first explanation, guided practice, independent practice and later application. Trace actual learner tasks through it, including early register work, memory, loops, calls and MSA, then representative late file, codec and video tasks. Map many-to-many in the proposed design while preserving the current pairing in published sources until approval. Identify elective work so it cannot become an unstated prerequisite. Reconcile the historical roadmap's APNG subject with the current H.263 package inventory before deciding what the preserved project scope requires.

### 2. Review the curriculum and two-book boundary

Present the ledger, project crosswalk, candidate outcomes, publication boundary and proposed chapter sequence to the author. Decide which transferable skills need full foundation lessons, which mathematics and algorithms belong in labs, and how the interactive lessons support both. Agree on the treatment of existing human-authored passages and stable identifiers. Do not renumber chapters, replace the paired mapping, or relax an executable curriculum audit before the author approves the change and replacement checks are ready.

### 3. Pilot and obtain author acceptance

Edit an agreed small opening sequence, with its paired lab material if included in the pilot scope. Test the instructional pattern on register arithmetic and a contrasting memory or control-flow concept. Use a motivated concrete question, a small runnable example, a high-level mapping, a trace of actual machine state, prediction, variation, debugging and independent construction. Explain any harness and temporary assumption. Review the foundation/lab division, runnable examples, diagrams, practice and rendered pages. Record technical and pedagogical findings separately, and invite representative novice feedback when available. Obtain author review of the curriculum and representative pilot before scaling the rewrite.

### 4. Revise the approved sequence in tested increments

Proceed in dependency order, retaining each subject and ID. An initial wave covers machine state, representation, services, memory, branches, loops, calls and arrays (projects 001–006). A second covers integer algorithms, buffers, locality and fixed-point reasoning (007–012). A third covers bounded interfaces, records, streams, parsing and reusable programs (013–018). A fourth covers scalar and vector kernels, measurement, checksums and arithmetic transformations (019–027). A final wave covers file formats and capstones (028–035), subject to the inventory decision above. These are coverage groups, not an approved chapter order.

For every foundation chapter, state observable outcomes and teach transferable operations through small examples before their application. Build the solution in stages and show what changes, why and how to check it. Move domain-specific walkthroughs to the lab while retaining useful foundation cross-references. For every lab, teach its artifact, domain model, hand-traceable case, algorithm, implementation milestones, debugging strategy and independent contract. Fade scaffolding as prior skills accumulate. Update front matter, glossary, indexes, cross-references and companion includes as necessary without creating duplicate active sources.

### 5. Align interactive and assessment material

At each increment compare the printed explanation with the native lesson, package manifest, public checks and private companion. Preserve package, step, quiz and figure IDs; update content versions, digests and consumers when contracts change. Keep guided observation distinct from free-writing grading. Test a reference implementation, a meaningfully different implementation and deliberate faults against observable behavior. Identify missing essential MARS checks without weakening the objective; upstream changes need separate authorization and upstream instructions. Keep independent solutions, answer keys and private cases in mars-book-instructor, and inspect student exports for disclosure.

### 6. Verify, integrate and accept

Verify architecture statements against pinned MIPS64 Release 6 and MARS sources, distinguishing ISA, simulator and course conventions. Run every changed runnable example and compare actual output or state with the prose. Use actual light-theme IDE captures with raw PNGs and receipts for claimed observations; run the required `clean cleanSandbox runIde` tasks before each upstream sandbox launch. Keep schematics visibly distinct from captures. Build both PDFs, inspect changed pages and figures at print size and in grayscale where useful, check links and tagged structure, and keep human accessibility review separate from automated checks.

Run `python3 tools/course.py validate`, `python3 tools/book.py build` and `python3 tools/course.py build` after relevant changes; run private verification and distribution checks when bindings or contracts change. Review each increment for prerequisites, mental model, construction, cognitive load, transfer, visual reasoning, practice, technical accuracy, two-book scope and layout. Do not average away a blocking defect. At completion, read both books continuously, trace representative independent tasks back to instruction, account for every approved project subject and stable ID, rebuild distributions, check confidentiality and licenses, and seek author acceptance. Report technical verification, pedagogical review, author acceptance and outstanding learner/accessibility review independently. A passing build or simulated novice review is not final acceptance.
