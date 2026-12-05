# Documentation guide

Project policies are organized by responsibility. The current native books, lesson manifests, package contracts, capture receipts and executable validators remain authoritative for their actual content and behavior.

| Policy | Scope |
| --- | --- |
| [Authoring](authoring.md) | Audience, pedagogy, editorial voice and human authorship |
| [Curriculum](curriculum.md) | Audit and candidate progression; not an approved redesign |
| [Publication](latex-publication.md) | Native LaTeX, typography, highlighting and accessibility |
| [Assessment](assessment.md) | Behavioral contracts and equivalent solutions |
| [Interactive lessons](interactive-design.md) | Main-plugin instruction and progress |
| [Capture](capture-workflow.md) | Native IDE observations and receipts |
| [Release](releasing.md) | Validation, confidentiality and distribution |

Technical references: [package format](package-format.md), [lab import](lab-import.md), [H.263 assignment profile](h263-profile.md), [source formatting](source-formatting.md), and [authoring plugin](../tools/authoring-plugin/README.md). Native lesson paths are listed in [the current index](../lessons/index.json).

## Historical evidence

Git preserves original evidence without a second active policy tree. `git show b9f61e16c56273dbd66e36f9f958943061dbb635:docs/capture-workflow.md`, `docs/latex-publication.md` and `docs/native-validation.md` at the same commit retain the full capture and publication milestones, measured assertions and outstanding-review statements. Existing raw PNGs, receipts and executable checks remain in place. Historical status reports are not current claims.

The pre-cleanup revision `add96467c05716ad202228e14c91b9a0337e4ea0` retains the original roadmap, curricular audit and outcomes, acceptance and completion records, editorial log (`book/editorial-log.json`), interactive design and course policy, and technical verification references. Use `git show add96467c05716ad202228e14c91b9a0337e4ea0:docs/FILE` for the following historical specifications, consulting current manifests and upstream implementation before applying them:

- `console-case-data.md`, `function-case-data.md`: case schemas and tooling.
- `native-cbor-checks.md`, `native-chacha-checks.md`, `native-qoi-checks.md`, `native-debug-file-inputs.md`: native checks and fixture evidence.
- `h263-grader-revision.txt`: exact historical grader revision binding.
- `course-policy.md`, `interactive-design.md`, `intellij-tutor-investigation.md`: settings, state, proposals and API findings.
- `roadmap.md`, `revised-learning-outcomes.md`, `revised-curriculum-audit.md`: original project inventory and audit evidence.
- `verification.md`, `restructuring-acceptance.md`, `restructuring-completion.md`, `initial-draft-status.md`: historical execution, review and outstanding work.

The `archive/v0` and `archive/v1` tags retain earlier editions. Do not reactivate their manuscripts or interpret historical commands as current tooling.
