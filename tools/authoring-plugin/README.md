# MARS Book Authoring

This is a separate IntelliJ plugin depending on the packaged MARS plugin. It does not
add a trainer to the student plugin. The first utility captures actual language colors;
an opt-in Debug capture batch is implemented. Interactive lesson progression belongs in the main MARS plugin; native print composition belongs in the book.

`BookHighlightExporter.capture` reads a committed, analyzed MIPS editor document. It uses
the registered IntelliJ editor highlighter for lexical colors and the document's additional
syntax markup for semantic colors. It resolves both against the named default light scheme
without changing the active editor or application scheme. Diagnostic, selection, breakpoint,
and caret layers are excluded. Public IntelliJ APIs supply all production behavior.

Offsets are Unicode code points so the Python renderer can reproduce the exact spans,
including comments containing supplementary characters. The export records the complete
source, SHA-256, attribute keys, RGB colors, and bold/italic attributes. The batch test adds
the IDE build, MARS plugin version, and exact plugin archive digest.

After editing native assembly listings:

```sh
python3 tools/book.py export-input
cd tools/authoring-plugin
./gradlew test buildPlugin \
  -PmarsPluginArchive=/absolute/path/to/plugin-1.0-SNAPSHOT.zip \
  -PhighlightInput="$PWD/../../build/highlight-input" \
  -PhighlightOutput="$PWD/../../images/highlighting/intellij-light.json"
```

Use JDK 25. Jupiter platform fixtures load the real dependency plugin and run IntelliJ's
highlighting before exporting each snippet. Tests also cover semantic roles, Unicode
coverage, scheme preservation, empty input, and rejection of another language. This command
runs tests and builds the authoring plugin; it does not launch the graphical IDE.
Before every graphical test IDE launch, run the actual Gradle tasks `clean cleanSandbox runIde`.
Use a dedicated test instance and a light theme for all future screenshot captures.

The Python package in `../pygments` registers a `mars-idea` lexer and `mars-idea-light`
style for minted. The lexer replays these exact exported spans. It does not contain a
second MIPS grammar, instruction catalog, symbol resolver, or independently chosen palette. The print style darkens only exported colors below
4.5:1 contrast on white; original RGB values remain in the receipt.
A changed listing fails until its export is refreshed. Code text remains native LaTeX
source; highlighting metadata cannot change the chapter's composition.

API contracts were checked in the read-only IntelliJ 2026.3 reference checkout:
EditorHighlighterFactory, HighlighterIterator, DocumentMarkupModel, RangeHighlighter,
HighlighterLayer, and EditorColorsManager. The implementation uses the public named-scheme
lookup rather than the internal default-scheme convenience method. The Gradle dependency
uses the supported [localPlugin API](https://plugins.jetbrains.com/docs/intellij/tools-intellij-platform-gradle-plugin-dependencies-extension.html).


## Automated Debug capture batches

`BookCaptureActivity` is installed only in this authoring plugin, which declares
MARS and IDE Features Trainer dependencies. An ordinary project launch does nothing:
the activity requires `mars.book.capture.plan` and an exact matching fixture project.
It does not add classes, extension points or a trainer dependency to MARS.

A local plan identifies the package/version, public and upstream commits, any dirty
upstream source digests, an absolute fixture root, a new output directory and figures.
Each figure supplies a relative source, its SHA-256, one unique checkpoint label,
viewport dimensions and expected rendered debugger rows. Each row assertion names
its callout and literal text fragments that must occur together in exactly one visible
row. Keep completed fixtures and plans in the private instructor workspace.

```sh
./gradlew test buildPlugin verifyPlugin -PmarsPluginArchive=/absolute/path/to/plugin.zip
./gradlew clean cleanSandbox runIde \
  -PmarsPluginArchive=/absolute/path/to/plugin.zip \
  -PbookCapturePlan=/absolute/private/path/plan.json \
  -PbookCaptureProject=/absolute/private/path/project \
  -PbookCaptureTrustFixture=true
```

The last property is optional and explicitly prepares only that generated fixture's
trusted location in the disposable authoring IDE configuration. It refuses an external
configuration directory. It neither changes the user's regular IDE configuration nor
disables project trust. Every graphical launch still executes the actual three tasks.

The driver selects IntelliJ Light and its light editor scheme, hides the project pane,
opens the source with the current nonblocking editor API, installs the native MARS
line breakpoint and launches its normal Debug configuration. Public daemon events
observe completed analysis passes; unrelated in-memory editors are ignored. The driver
waits for the expected source stop, visible values and stable rendered rows. It refuses
an edited fixture, ambiguous row match, clipped callout, changed capture window,
resumed session or existing output. Per-figure and batch deadlines bound failed waits;
owned sessions, breakpoints and analysis listeners are cleaned up on cancellation.

The raw PNG remains unannotated. Its receipt records native UI bounds, observed row
text, the source stop, actual locale and viewport, the IDE build, source provenance,
MARS archive digest and installed authoring JAR digest. Native Swing bounds resolve the callouts. Trainer highlights are cleared without drawing a temporary overlay during capture, so the PNG stays unannotated and the print annotations remain native LaTeX. The platform remote-driver
screenshot transport belongs to the external test process; this installed plugin uses
JDK screen capture restricted to its own IDE root instead of depending on that transport.
It saves the highest native-resolution variant and scales logical UI callout bounds to
PNG pixels. The receipt records the measured scale and actual PNG dimensions.

The current graphical fixture uses video recipe `s05-1` and fills only the first five
construction regions. The next pointer-advance region remains unfinished. Two normal
Debug launches stop at `video_group_counted`: one captures the integer count; the other
expands the actual MSA register group, `$w2` and its 32-bit lane row. Receipts identify
the common source/checkpoint and the separate views. The native print composition is now integrated as the verified step-five book
figure, with the original captures retained alongside editable LaTeX annotations.
No figure plan is marked verified solely because this smoke batch succeeds. Run-only
console capture, stdin handling, full chapter batches and
interactive quizzes/progression remain later work in this same separate plugin.

API contracts were inspected in the pinned read-only checkout: `ProjectActivity`,
`FileEditorManager.openFile(FileEditorOpenRequest)`, `DaemonCodeAnalyzer.DaemonListener`,
`ConfigurationType`, `ExecutionEnvironmentBuilder`, `XLineBreakpointType`,
`XBreakpointManager`, `XDebugSession`, `LafManager.installedThemes`,
`SimpleColoredComponent` and `LearningUiHighlightingManager`. Jupiter tests cover
fixture identities, checkpoint ambiguity, row assertions, coordinate bounds and both
native and in-memory file notifications. The real graphical trial separately exercises
the installed MARS debugger and native screen capture.


For complete dependency resolution, verify the authoring and local MARS ZIPs together.
The Gradle `verifyPlugin` task accepts one archive and can report the unpublished
MARS dependency as missing. The verifier's supported `@file` input accepts a text
file containing the two archive paths, one per line:

```sh
java -jar /path/to/verifier-cli-all.jar check-plugin @plugins-to-verify.txt \
  /path/to/IDE -verification-reports-dir /path/to/new-reports
```

Check the authoring plugin's own verdict and dependency report, not only the process
exit code. Both current local plugins are compatible with the pinned IDE; the authoring
plugin has seven experimental API uses and no internal or invalid override-only API
uses. Experimental public APIs are permitted on the pinned target. Metadata inspection
uses `PluginDetailsService`; the activity receives its own descriptor through
`PluginAware`. The paired input follows the official
[Plugin Verifier input contract](https://github.com/JetBrains/intellij-plugin-verifier#plugin-path-specification).


The current driver also waits for the native editor's visible “Analyzing” and
“Indexing” labels to disappear. It checks ordinary Swing labels rather than the
platform's internal analyzer-status classes. Notification balloons in the dedicated
capture instance are hidden through the public notification API without expiring the
notifications. The gate checks for their return before and after capture. The latest
private proof has a settled checkmark, a white register view and no overlay or balloon.
Twenty-eight Jupiter tests and the actual vector and three-view index batches cover the current
implementation. Full chapter capture batches remain incomplete. The step-five native composition
has passed color/grayscale review; independent accessibility review remains pending.


### Native tool execution selection

Tool-view capture identifies the owned execution through the native dropdown's public
cell renderer. Other dropdowns, such as cache geometry and replacement controls, do
not affect selection. Exactly one displayed execution item must match across the
view: duplicate items in one dropdown or matches in multiple dropdowns reject the
observation before changing any selection. Changing to the owned execution requires
a subsequent observation before capture can proceed. Jupiter tests cover unrelated
settings controls, missing and ambiguous executions, and rendered labels that differ
from the underlying model text. This shared selection support alone does not verify a cache-view figure.

### Native data-cache capture

A dedicated Debug `cacheView` supplies `blocks`, `wordsPerBlock`, `placement`
(`direct`, `full`, or `set`), `ways`, `replacement` (`lru` or `random`), exact
`accesses` and `misses`, and `logging`. The driver selects the owned execution in
MARS's existing Data Cache Simulator. Source-header settings must configure the
cache before execution; the capture driver never applies settings, resets counters,
or reads simulator models.

The driver expands Cache Settings through the native disclosure's standard Swing
accessible action. Public label associations identify each geometry dropdown. Native
renderers supply its displayed selection. Eight observed rows cover the five settings,
capacity/accesses, hits/misses, and rounded hit percentage. The percentage must agree
with both its printed label and progress bar. All annotated controls must be fully
visible. The logging checkbox is also checked; its collapsed section is not annotated.
Receipts retain the expected cache contract, observed rows, selected execution and
logging state. Values and callout bounds are checked again after the photograph.
Cache panels cannot mix memory, register, bitmap, or other tool-view assertions.

The pinned IntelliJ DSL implementation assigns ordinary `JLabel.labelFor` associations
and exposes disclosure state/actions through `AccessibleContext`. The authoring code
uses those standard Swing contracts, without importing their internal implementations.
Jupiter fixtures cover valid mapping modes, cold/rounded counters, stale or duplicate
values, clipping, disabled controls, logging/connection state, disclosure behavior,
and incompatible capture modes. Actual chapter figures require a separate graphical
capture batch and independent model checks; unit tests alone do not certify screenshots.

### Native debugger view selection

An optional `debuggerView` selects displayed tree paths relative to the debugger's
hidden root. It uses the existing native renderer, expansion and scrolling APIs:

```json
{
  "collapse": [["Integer registers"]],
  "expand": [["MSA vector registers"], ["MSA vector registers", "$w2"]],
  "reveal": ["MSA vector registers", "$w2", "32-bit integer lanes"]
}
```

Paths must identify one native tree and one exact displayed name at each level.
Missing asynchronous children are retried within the figure deadline; duplicate
matches and contradictory collapse/expand paths fail. A model object's diagnostic
`toString()` is not its displayed label. The driver reads the public cell renderer
rather than depending on the debugger's internal node classes. Revealed rows must be
fully visible before the normal value and stable-layout checks can pass.

A batch waits for each owned Debug process to terminate before launching the next
view. It also requests a new public daemon analysis pass for each view, including
when two figures use the same unchanged source. Progress files contain diagnostic
observed rows; only the final receipts and `batch-complete.json` attest completion.


### Native memory capture

An optional `memoryView` selects MARS's existing Memory tab for the owned Debug
process. Its `address` is an unsigned hexadecimal value resolved from the actual
prepared fixture; `minimumHeight` defaults to 400 pixels. Row assertions still match
one complete visible rendered row. An optional `column` of Address, Bytes, ASCII or
Words resolves the annotation rectangle to that cell. The row's source address and
bytes can therefore be checked while a print panel enlarges only its word cells.
The driver does not read simulator memory directly or import MARS implementation
classes. The current private fixture derives addresses and expected bytes through
the existing public grading API before launching the IDE.

`RunContentManager.findContentDescriptor` identifies the owned process. Its public
`RunnerLayoutUi` selects the existing MARS content, and the standard public Variables
content ID returns to the register view. This avoids the obsolete session UI and
run-content getters. Native bundle escaping is handled when matching the combined
Threads & Variables title used by another platform layout. Captures must fit entirely
inside their actual screen; requested frames are centered before capture.

The public `ToolWindow` interface has no setter for a docked pane's height. The
authoring plugin operates the existing public `ThreeComponentsSplitter` containing
the bottom tool window, retaining room for the source editor. It changes no platform
implementation and references no internal pane class. Table rows must be fully
visible horizontally and vertically; clipped values cannot pass their assertions.
The native layout and API contracts were inspected in the read-only pinned checkout,
and the exact installed plugin passed dependency-resolved Plugin Verifier checks.
The actual index batch captures directory rows, context rows and a return to the
register tab. Those views now form the native index-publication figure. Other book captures and
independent accessibility review remain pending.


### Native bitmap capture

A dedicated `bitmapView` panel selects the native Bitmap Display editor opened by
ordinary source-header settings. It supplies `columns`, `rows`, a hexadecimal
`address`, a relative `expectedRgb` file, its `rgbSha256`, and a callout `label`.
The file contains row-major RGB888 pixels from the independently checked fixture.
Bitmap panels have no debugger-row assertions or memory/tree navigation request;
other raw panels show the same checkpoint's register state.

The authoring plugin uses public `FileEditor` and Swing contracts. Native tooltip
hit testing locates the actual painted viewport without reproducing MARS layout
code. Every cell must expose the expected coordinates, address, and exact RGB value.
A native offscreen paint must also match every expected pixel exactly. The plugin
then captures its own IDE root and checks the corresponding screen pixels. Owned
bitmap tabs are closed between launches, including those opened during register
captures. No simulator state is changed by this driver.

`screenChannelTolerance` defaults to zero. The arm64 Mac record fixture explicitly
uses three after retained logical- and native-resolution diagnostic captures both
showed differences of at most 3/255 per channel. This applies only to the screen
photograph; native tooltip and rendered-pixel checks remain exact. Receipts record
the exact native pixel counts, screenshot error histogram, maximum channel error,
and sampled screenshot RGB digest. Larger differences reject the image and retain
it as failed diagnostic evidence. The PNG is never recolored to match the fixture.
This distinction avoids presenting a screen photograph as a numeric decoder oracle.

The ordinary MARS bitmap feature used by this fixture first appears at upstream
commit `76edb47b728f72d4669269d56f20320d6d50f4cd`: custom framebuffer addresses and
an optional `initial=true` source-header setting. Initialized pixels are captured
before execution without simulated memory-access events. The default remains
write capture. These are general display features; screenshot orchestration and
all book-specific classes remain solely in this dependent authoring plugin.

The optional photograph bound accepts values from zero through eight. It still
defaults to exact comparison. The mandatory-full encoder fixture uses six after
retained native- and logical-resolution captures measured that maximum on its
darker palette. The earlier decoder fixture retains its bound of three. Neither
setting relaxes the exact address, tooltip RGB, native rendering, or independent
encoded-byte checks. A bound is explicit per fixture; successful raw receipts retain
the actual histogram rather than claiming exact photograph colors.


### Console input and genuine Debug steps

A Debug fixture can supply `standardInput`, bounded to 1024 newline-terminated ASCII
characters. The driver writes it once through the owned process handler's public
standard-input stream on the I/O dispatcher and flushes without closing that stream.
It does not change simulator registers or memory. This is fixture input delivery;
console echo and Run-only screenshots require their own native UI observations.

An optional `stepFrom` list identifies successive source labels at which the owned
Debug session must be suspended before each public `XDebugSession.stepOver(true)`
request. The initial breakpoint is placed at the first such label. Capture still
requires the declared final `checkpoint` and all exact visible-value assertions.
For the console example, stepping from `calculate` and then `after_addu` reaches
`report`. These are actual Debug steps through the illustrated real instructions.
Receipts retain the supplied input and each observed pre-step source boundary.

The current API contracts were inspected in the read-only IntelliJ 2026.3 source:
`ProcessHandler.getProcessInput`, `isStartNotified` and `XDebugSession.stepOver`.
The boolean step argument ignores unrelated breakpoints; it does not claim that
all pseudo-instructions are single machine instructions. Four additional Jupiter
tests cover exact input bytes, stream lifetime, rejected input/processes, broken
pipes and distinct step-boundary validation. The graphical fixture separately
verifies actual input consumption and native stepping.


### Starter editor and completed Run captures

`mode: "editor"` observes exact, unique `editorCallouts` in an unchanged source
editor without creating an execution process. `mode: "run"` requires `standardInput`
and a `runView` with the expected prompt, exact process stdout, rendered console
prefix and text callouts. Neither mode can request debugger rows, steps or memory.

The Run driver subscribes to the public execution lifecycle before launch and
collects stdout/stderr from only its owned process. After the prompt is visible,
it uses the console editor's native typing and Enter handlers. Those handlers
perform the actual echo and input delivery. Capture requires exit zero, exact
stdout, empty stderr, flushed console output, unique visible text ranges and stable
native bounds. The same source, text and bounds are checked after photography.

The inspected pinned API sources are `ExecutionListener`, `RunContentDescriptor`,
`ConsoleView`, `TypedAction`, `EditorActionManager` and the native console handlers.
The installed implementation uses their public contracts; it does not access the
internal `ConsoleViewImpl` class. Original PNGs and observed UTF-16 text ranges
remain separate from subsequent native LaTeX annotations. Four additional Jupiter
tests cover mode isolation, required output evidence, bounded callouts and exact
unique editor offsets, including supplementary Unicode characters.

The chapter 11 trial now supplies an actual twelve-panel cache capture batch. Four
native cache views agree with independently derived traversal and LRU expectations:
30/8, 24/7, 512/128 and 512/344 access/miss pairs. The exact installed authoring JAR
is bound to 63 passing Jupiter tests and compatible dependency-resolved IntelliJ
2026.3 verification. The batch used the real `clean cleanSandbox runIde` tasks.
Four reviewed native LaTeX plates retain the original images and editable callouts;
independent accessibility review and interactive progression remain open.

### Native register value base

An optional Debug `valueBase` of `hex` or `decimal` is restricted to dedicated
register captures. The driver finds the native Hexadecimal MARS Values toggle in
the toolbar's materialized `DefaultActionGroup` children and uses the public
`ToggleAction` selected-state contract. It never expands dynamic action groups or
calls the override-only `ActionGroup.getChildren(AnActionEvent)` method. The pinned
IntelliJ implementation explicitly supports `getChildActionsOrStubs()` for this
inspection; native debugger settings are registered in a materialized gear group.

A change requires a later observation after the normal MARS views rebuild. Expected
rendered register rows still have to match. The native toggle state is checked again
before and after the photograph and recorded alongside the requested base. Missing
or ambiguous matching toggles cannot pass. No MARS setting service or implementation
class is imported, and no simulator register, memory or execution state is edited.

The chapter 12 graphical trial now verifies eight native panels, including both
hexadecimal and signed-decimal overflow views at the same fixture/checkpoint.
The exact installed JAR is bound to all 67 passing Jupiter tests and compatible
pinned dependency-resolved API evidence. Four reviewed native LaTeX figures retain
the original photographs, numeric receipts and twelve editable explanations.
Independent accessibility review and interactive lesson progression remain open.

Chapter 16 adds progress diagnostics for native bitmap editor selection, canvas size, tooltip values and painted-pixel mismatches. Diagnostics preserve all existing rejection conditions and pass a new Jupiter test; the full suite now has 68 tests. The completed paired local-archive verifier reports compatibility with nineteen experimental public API usages and no internal or override-only issues. Complete verification must use an immutable authoring ZIP copy outside build before any clean task; a prior attempt failed when clean removed the verifier's input ZIP. The accepted installed JAR is bound to that immutable archive.

## Read-only file fixtures for authoring captures

A Debug figure may opt into `fileFixture` with one guest path, input octets, a positive
maximum read size, an optional failure offset, missing-path behavior and the exact
expected open/read/close operations. This is an explicit in-memory fixture, not an
ordinary host-file photograph. The controller binds it to the exact source digest
for one capture, and the public MARS I/O customizer supplies fresh descriptor and
cursor state. Unregistered projects and sources retain their default environment.
An ambiguous second launch of the same registered capture is refused.

Before photographing the checkpoint, the driver requires the exact operation list
and no open descriptors. Lifetime cleanup has its own evidence and cannot count as
a guest close. After stopping its native Debug process, the controller writes a
separate `-io-closed.json` receipt proving disposal without leaked guest descriptors.
Source edits, unexpected operations, incomplete execution and existing outputs fail
the capture. No simulator memory or register values are changed by the driver.

The fixture and its registry are entirely in this separate plugin. MARS supplies
only the general public `MarsSyscallEnvironmentCustomizer` extension point. The
MARS distribution has no authoring classes or capture controller. Its student
instructional system uses the native Features Trainer independently of this plugin.

For complete local API verification, supply both immutable plugin archives to the
Plugin Verifier's supported `@file` list. Verify that the dependency tree resolves
the exact MARS version and that compatibility, internal and override-only problem
files are absent. The default single-plugin `verifyPlugin` task cannot resolve an
unpublished MARS dependency from Marketplace. Never hide that gap with external
class prefixes or ignored compatibility problems.

The opt-in file fixture also supports bounded virtual output for intermediate Debug
checkpoints. Set `writable`, `maximumWrite`, `firstDescriptor` and exact
`expectedContentsHex` in the private capture plan. `expectedOperations` records the
actual accepted writes. `expectedOpenDescriptors` explicitly declares descriptors
still owned at the photographed checkpoint; it defaults to an empty list. A stopped
capture records those descriptors separately in `cleanupDescriptors`, without adding
a guest CLOSE operation. A full guest continuation must be verified separately by
the core check. This keeps short-write progress, routine completion and capture
cancellation distinct. Read-only fixtures retain their strict guest-close contract.
All virtual contents and cursors belong to one launch, and no fixture output reaches
the host filesystem. The implementation uses MARS's existing public syscall hook
and the native execution lifetime; the MARS plugin contains no authoring code.


## Native memory-unit walkthrough

A package-import plan may select `memoryUnit: true` together with
`nativePredictions: true`. This selects the memory driver instead of the older
byte-inspector-specific `nativeExecution`/`nativeDebug` switches; leave those
switches false. Bind one exact `002-single-pixel` archive with `memory-pixel.asm`
as its entry and two pinned local fixtures for `independent/red-component.asm`
and `independent/independent-copy.asm`. Completed fixture contents stay private.
The same path/hash checks apply before either source is used.

The first process clicks the actual inline questions, runs the unchanged worked
program, observes four ordered native Debug pauses, compares rendered register
and memory values, rejects both incomplete starters, and checks unsaved edited
programs. It then adds ordinary source notes and continues to the now-invalidated
Debug activity. It saves and closes the project normally. A second plan with
`resume: true` and the exact returned `entryDigests` reopens that project. It
repeats the invalidated Debug sequence and red-component check while preserving
the unchanged copy result and quiz history. It does not write saved progress or
inject source in the resumed process.

Document commands, saves and the Continue action use a write-safe nonmodal EDT
context. Read-only UI inspection may use the existing modal-inspection helper.
The complete receipt lists observations actually performed in that process; a
resumed check is not described as another starter failure or an unsaved edit.
Both routes require the actual `clean cleanSandbox runIde` tasks before launch.

These walkthrough images are development evidence. Publication details use the
existing `BookCapturePlan` memory views and native cell-coordinate receipts, then
native LaTeX composition over unchanged PNGs. Never substitute a state model or
predicted pixel array for an IDE photograph.
