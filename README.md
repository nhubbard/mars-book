# Programming the machine with MARS

The current publication has two directly edited native LaTeX books:

| Book | Source | Compiled reading copy |
| --- | --- | --- |
| Instruction book, *Programming the machine* | [revision/learning.tex](revision/learning.tex) | [build/native/main.pdf](build/native/main.pdf) |
| Written lab companion | [revision/lab-book.tex](revision/lab-book.tex) | [build/native/lab-book.pdf](build/native/lab-book.pdf) |

The instruction book explains the machine and develops worked programs. The lab
book supplements the interactive IntelliJ lessons with predictions, observations,
fault diagnosis and independent variations. The current drafts have 201 and 245
PDF pages respectively. Human walkthrough, substantive editing and accessibility
review remain separate work; see the [completion record](docs/restructuring-completion.md).

## Build and read

After the [font and minted setup](docs/latex-publication.md), run from this folder:

```sh
python3 tools/book.py validate
python3 tools/book.py build
```

Both commands select the two current books by default. The build compiles their
native includes and publishes the reading copies linked above. It also retains
`build/native/learning.pdf` as a compatibility copy for existing proof links.
Build just one book with `--entry revision/learning.tex` or
`--entry revision/lab-book.tex`. The detailed source map, chapter notes and review
proofs are in [revision/README.md](revision/README.md).

## Student materials and authoring

- [revision/lessons/](revision/lessons/) contains the restructured student projects
  and native guided lesson definitions. The current local course bundle is
  `build/mars-course-2026-11-23-student.zip`.
- [packages/](packages/) retains the original student exercise packages and public
  executable checks. [tools/course.py](tools/course.py) validates and packages them.
- [docs/](docs/) records publication, curriculum, capture and verification contracts.
- [tools/authoring-plugin/](tools/authoring-plugin/) automates publication captures
  in a separate plugin that depends on MARS. Instructor solutions, answer keys and
  private grading cases remain in the separate `mars-book-instructor` repository.

## Original manuscript archive

The original 1,819-page draft is no longer the default build or reading copy.
Its editable source remains intact in `main.tex` and `includes/`. The previous
repository overview is [archived here](docs/archive/initial-draft-readme.md).

The previous compiled manuscript and its main auxiliary files are preserved under
`build/archive/initial-draft/`. To compile that manuscript explicitly:

```sh
python3 tools/book.py build --entry main.tex
```

That command writes `build/archive/initial-draft/main.pdf`; it cannot replace the
current instruction book at `build/native/main.pdf`. No chapter prose, human
passages, instructor material or screenshot evidence is regenerated during cleanup.
