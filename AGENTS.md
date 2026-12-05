# Authoring rules

This public repository contains student material only. Keep solutions, answer keys, private grading cases, and instructor archives in `mars-book-instructor`; never copy that repository into this Git history. Git tags `archive/v0` and `archive/v1` preserve older editions.

Edit `main.tex`, `lab-book.tex`, and their native `includes/` directly. Do not generate TeX from JSON or Markdown or overwrite edited prose as a build side effect. The current chapter and lab filenames match by number. Human prose changes require an editorial request. Keep screenshot PNGs, semantic descriptions, and capture receipts; never claim a recipe is an actual capture. Follow `docs/writing-style.md` and `docs/capture-workflow.md`.

Use the pinned MARS MIPS64 Release 6 implementation and educational syscall ABI. Check architecture claims against source and documentation. Preserve stable lesson, activity, package, quiz, and figure IDs, updating every consumer of a changed path or contract. Use state and output checks, accept equivalent implementations, and add missing essential checks upstream. Read upstream `AGENTS.md` before editing MARS; new plugin code uses Kotlin, public IntelliJ APIs, and Jupiter tests.

Validate the course and build both PDFs and the student distribution after changes. Verify tagged PDF accessibility after template changes. The instructional system belongs in the main MARS plugin; the separate authoring plugin in `tools/authoring-plugin/` handles publication captures. Commit each tested implementation phase.
