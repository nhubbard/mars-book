# Curriculum redesign proposal

Status: proposed, pending audit of both books and interactive lessons. Do not treat this as an approved chapter sequence.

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

Inventory all 35 original projects from the roadmap and actual package manifests. For each lab identify its stable ID, entry skills, new domain concepts, learning objectives, guided activities, independent task and assessment evidence. Map entry skills to foundational lessons by stable references. Map many-to-many, not by chapter number. Verify every required skill is taught and practiced before it is required; elective labs must not silently become prerequisites. Preserve current executable audit behavior until replacement checks are reviewed and implemented; do not simply disable a failing check.

Use the existing revised-learning-outcomes and revised-curriculum-audit documents as baseline evidence, not immutable design constraints. Test candidate lessons against actual student tasks. Keep LaTeX include order authoritative for publication composition; a curriculum index is not a prose generator.

## Pilot acceptance

Select a representative foundations chapter (register arithmetic is a strong candidate) and a second concept involving memory or control flow. Verify runnable examples and diagram states, inspect rendered pages, and apply the skill's rubric. Obtain author approval before broad manuscript rewrites. Invite representative learner evaluation when available; report it as outstanding until performed.
