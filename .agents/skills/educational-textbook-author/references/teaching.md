# Instructional writing and worked examples

## Teach a mental model

Start with a question a learner can recognize. Explain what objects exist, what operation happens, what changes, and what does not. Then name the concept. Use concrete values and trace them. Generalize after the example. Explain the difference between an analogy and actual semantics.

A useful sequence is motivation → model → minimal example → trace → prediction → variation → independent application. Adapt the sequence to the subject; do not mechanically label every step or force every chapter into identical subsections.

## Contrast: description versus instruction

Weak: "The call transfers control and supplies a link. Retain the incoming continuation across nested calls."

Better: "When a function finishes, how does the processor know where to continue? A call records the address to return to. In MIPS64, the call instruction places this address in `$ra`. If the function calls another function, the new call replaces `$ra`. We must save the old address somewhere before that happens."

Then show a simple call, follow the return address, and demonstrate a nested call using an actual trace. Introduce the word continuation after the student sees what it means. Explain stack storage only when that need is clear. The expanded paragraph alone is not a complete lesson.

Weak: "Derive the effective address and validate the footprint."

Better: show a four-byte array element at a concrete base; calculate an offset together; identify the bytes touched; give a second address for the learner to calculate independently. Introduce effective address as the name for the computed address. Teach the distinction between an element index and byte offset.

## Code examples

Use the shortest example that reveals the concept, not the shortest clever implementation. Show high-level equivalents when the audience knows them, with variable-to-register or variable-to-memory mappings. Explain deliberate differences in width, overflow, lifetime, or language semantics. Prefer explicit straightforward operations before optimizations. Avoid unexplained magic numbers, irrelevant error handling, or a novel domain algorithm in the first example.

Give each listing a reading purpose. Identify inputs, expected output or observable state, and the execution point being observed. Label fragments and provide a runnable harness when appropriate; explain unavoidable setup and exit boilerplate without requiring premature mastery. Use comments to explain intent and unfamiliar syntax, not to restate every mnemonic. Keep code and explanatory trace synchronized with the actual executable source.

## Progressive precision

Never replace an accurate statement with a misleading simplification. State the safe example domain, then add the architecture note or later reference. Essential restrictions belong before the first affected operation; obscure exceptions can wait until relevant. When students use a provided scaffold, clearly state what it does and when its internals will be taught.

## Writing voice

Use direct, warm, adult instructional prose. Prefer verbs and concrete subjects over abstract nouns. Address the reader naturally without patronizing reassurance. Ask meaningful questions whose answers advance understanding; avoid rhetorical filler. Repeat key concepts in a new context, not by paraphrasing the previous paragraph. Definitions and formal proofs are valuable when motivated; they are not substitutes for examples.
