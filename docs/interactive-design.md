# Interactive lessons

The student instructional system belongs in the main MARS plugin, per the 20 November 2026 scope decision. Capture and publication automation belong in the separate authoring plugin that depends on MARS. Use supported public Features Trainer and IntelliJ APIs; verify the pinned SDK before changes. Follow upstream AGENTS.md for authorized work, including Kotlin, Jupiter tests and tested commits.

Guided mode introduces concepts through focused explanations, source regions, predictions, actual runs or debugger observations, quizzes and hints. Free writing gives less scaffolding while retaining the same behavioral contract. The printed books and interactive content use compatible versioned package material but do not generate one another's authored prose.

Keep instructor course policy separate from content and student progress. Bind progress to course, stable package ID, version, digest and relevant source revision. Changes invalidate dependent execution checks without unnecessarily erasing written reasoning or hint history. Preserve working copies during explicit edition migration. Use isolated assessment sessions where appropriate. Check actual implementation and current supported formats before changing behavior; [lab-import.md](lab-import.md) and [package-format.md](package-format.md) describe current delivery contracts. Historical design and course policy are indexed in [the documentation guide](README.md).

## Course settings

The verified first-unit implementation exposed hint release, predictions, guided prerequisites, free-writing availability and completed-assessment limits under Settings → Tools → MARS Learning. Its shared policy lived in `.idea/mars-learning.xml`; personal progress and hints belonged in `.idea/workspace.xml`. These local controls provide formative guidance, not a secure examination boundary. Guided/free-writing transitions must preserve work and must not award unearned execution credit. Consult the pinned MARS implementation for current options and the historical course-policy record for detailed first-unit behavior and verification.
