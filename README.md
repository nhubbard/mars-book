# MARS programming the machine

This repository is the current student publication. Native LaTeX in `main.tex`, `lab-book.tex`, and `includes/` is the editorial source. The books contain 27 paired chapters and labs. The interactive course has 36 native lessons and 35 exercise packages under `lessons/`; identifiers remain stable. Instructor answers and private checks live only in the separate `mars-book-instructor` repository. Git tags `archive/v0` and `archive/v1` retain the earlier editions.

## Build

On the configured macOS authoring machine:

```sh
python3 tools/book.py build
python3 tools/course.py validate
python3 tools/course.py build
```

The outputs are `build/main.pdf`, `build/lab-book.pdf`, and `build/student-course.zip`. `tools/book.py` compiles the directly edited TeX and checks highlighted code against the IntelliJ export. It never generates prose. `tools/course.py` validates all current lesson identifiers and packages, then bundles both books, native labs, and public exercise packages.

Individual exercises remain available with `python3 tools/course.py validate --package ID` and `python3 tools/course.py build --package ID`. `tools/native_lesson.py` exports a single native lab. The authoring plugin is in `tools/authoring-plugin/`.

## Layout

- `includes/chapters/` and `includes/labs/`: matched numbered LaTeX entries.
- `includes/companions/`, `includes/figures/`, `includes/frontmatter/`, `includes/backmatter/`: directly edited publication material.
- `code/labs/`, `code/checks/`, `code/construction/`: published source examples, checks, and construction tools.
- `images/captures/` and `images/highlighting/`: actual capture assets, receipts, and accessible source highlighting.
- `lessons/ID/`: native lessons and, where present, an exercise `package/`. `lessons/index.json` maps native lessons to the written labs.

The MARS source and architecture documentation govern instruction and syscall claims. The book is a technical draft pending author, learner, and assistive technology review. See [the documentation guide](docs/README.md) for project policies and technical references, `docs/lab-import.md` for student import instructions and `docs/h263-profile.md` for the restricted video profile.
