# MARS 5 / MARS64 project profile

Apply when authoring the MARS64 books, subject to current repository instructions and verified implementation behavior. This profile reflects the author's stated two-book intent, not a fixed chapter list or a replacement for current source code.

## Audience and division

Assume introductory high-level programming, not assembly experience. The foundational book (*Programming the Machine*) supplies baseline machine understanding and transferable assembly skills required by the laboratory textbook. The latter teaches application algorithms, mathematics, and substantial assignments in depth. Preserve that boundary; do not expand the foundational book into a duplicate of the lab book or compress it into a reference manual. No mandatory page count.

## Foundation priorities

Map actual lab dependencies. Candidate topics include registers, PC and instruction execution, assembler syntax and pseudoinstructions, arithmetic and representation, bit operations, memory/addressing, console I/O, comparisons and loops, arrays and strings, functions and stack management, structures, file I/O, and scalar versus vector operations. Include other topics such as floating point or dynamic allocation when supported and relevant to the curriculum. Teach ordinary small examples before graphics, DSP, compression, or codec projects. A simple device experiment may motivate a lesson but should not require several new concepts at once.

Use high-level pseudocode or a familiar language with explicit mappings. Show actual debugger register and memory changes. Use MARS as a learning instrument from the opening lessons, not merely a final validator. Teach the IDE setup once and reinforce targeted workflows later. Do not invent UI controls, version requirements, memory addresses, or syscall behavior.

## Architecture accuracy

Verify against the selected MIPS64 Release 6 target, actual MARS implementation and relevant ISA reference. Distinguish course conventions from operating-system ABIs. Pay attention to word vs doubleword operations, required operand representations, sign/zero extension, immediate widths, pointer arithmetic, compact branch forbidden slots versus legacy delay slots, assembler expansion, register preservation and alignment, MSA lane widths and register aliasing. Teach these at the relevant point with small valid examples; do not front-load every restriction. Prefer architecture notes for nuances not needed to follow the example. Do not import classic MARS behavior without checking it.

## Specific regression examples

- First arithmetic lesson: observe a few register writes and an addition before requiring strings, multiple syscalls, and overflow theory. Explain the runnable harness separately.
- Memory lesson: distinguish address from contents using an ordinary scalar before using packed RGB and endian-sensitive pixel bytes.
- Loop lesson: translate a simple high-level countdown or summation before combining lookup tables, MMIO, segment masks, and pointer traversal.
- Function lesson: use a simple leaf routine, then two call sites, then a nested call whose return link needs preserving. Introduce stack slots and saved registers incrementally.
- SIMD lesson: show simple independent lane arithmetic before shuffles, packed RGB or filter kernels.
- Advanced domain material (Bresenham, Life, WAV, QOI, CBOR, PNG, video) generally belongs in lab instruction; retain small foundational examples of transferable skills and cross-references where useful.

## Repository discipline

The author has experienced both excessive expansion and excessive compression, alongside scattered revisions. Do not resurrect old manuscripts as active requirements, create another revision hierarchy, or duplicate listings. Inspect current canonical locations after repository cleanup. Reuse existing LaTeX infrastructure and canonical executable source. Keep proof receipts, hashes, grading internals and maintainer notes out of foundational prose unless directly relevant. For broad redesign, pilot and review before scaling; do not start a full rewrite merely by activating this skill.
