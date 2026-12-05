#!/usr/bin/env python3
"""Validate and compile directly edited LaTeX. Never regenerate prose from task metadata."""

import argparse
from contextlib import contextmanager
import errno
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "images/highlighting/intellij-light.json"
PRIMARY_ENTRIES = ("main.tex", "lab-book.tex")

CODE = re.compile(
    r"\\begin\{minted\}(?:\[[^\]]*\])?\{mars-idea\}\n(.*?)\\end\{minted\}", re.S
)
INCLUDE = re.compile(r"\\(?:input|include)\{([^}]+)\}")


def sources(entry="main.tex", root=ROOT):
    """Walk literal native includes in publication order; a path cannot leave this repository."""

    def visit(path, stack):
        path = path.resolve()
        if not path.is_relative_to(root.resolve()) or path in stack:
            raise ValueError(f"Escaping or cyclic LaTeX include: {path}")
        text = path.read_text(encoding="utf-8")
        yield path, text
        # This manuscript uses root-relative includes. Comments do not activate includes.
        uncommented = re.sub(r"(?<!\\)%[^\n]*", "", text)
        for name in INCLUDE.findall(uncommented):
            child = root / name
            if child.suffix != ".tex":
                child = child.with_suffix(".tex")
            yield from visit(child, stack + [path])

    return list(visit(root / entry, []))


def snippets(entry="main.tex", root=ROOT):
    return [
        match[1] for _, text in sources(entry, root) for match in CODE.finditer(text)
    ]


def validate(entry="main.tex"):
    document = json.loads(MANIFEST.read_text())
    if document["formatVersion"] != 1:
        raise ValueError("Unsupported IntelliJ export")
    records = {}
    for export in document["exports"]:
        source = export["source"]
        digest = hashlib.sha256(source.encode()).hexdigest()
        if digest != export["sha256"] or digest in records:
            raise ValueError("Corrupt or duplicate IntelliJ export")
        offset = 0
        for run in export["runs"]:
            if run["start"] != offset or not offset < run["end"] <= len(source):
                raise ValueError("Invalid Unicode highlight span coverage")
            offset = run["end"]
        if offset != len(source):
            raise ValueError("Incomplete highlight span coverage")
        records[digest] = source
    code = snippets(entry)
    for source in code:
        if records.get(hashlib.sha256(source.encode()).hexdigest()) != source:
            raise ValueError(
                "Source changed: export fresh IntelliJ highlighting with the authoring plugin"
            )
    print(
        f"Valid native composition: {len(sources(entry))} included files, {len(code)} highlighted code blocks"
    )
    return code


def export_input():
    folder = ROOT / "build/highlight-input"
    folder.mkdir(parents=True, exist_ok=True)
    for path in folder.glob("*.asm"):
        path.unlink()
    entries = list(PRIMARY_ENTRIES)
    for source in [source for entry in entries for source in snippets(entry)]:
        digest = hashlib.sha256(source.encode()).hexdigest()
        (folder / (digest + ".asm")).write_text(source, encoding="utf-8")
    print(folder)


def check_fonts():
    folder = Path(
        os.environ.get("MARS_FONT_DIR", Path.home() / "Library/Fonts")
    ).resolve()
    names = [
        "MinionPro-Regular.otf",
        "MinionPro-It.otf",
        "MinionPro-Bold.otf",
        "MinionPro-BoldIt.otf",
        "NotoSansMath-Regular.otf",
    ]
    for name in names:
        if not (folder / name).is_file():
            raise ValueError(
                f"Missing installed font {name}; set MARS_FONT_DIR to its directory"
            )
    data = (folder / names[-1]).read_bytes()
    count = struct.unpack_from(">H", data, 4)[0]
    tags = {data[12 + i * 16 : 16 + i * 16] for i in range(count)}
    if b"MATH" not in tags:
        raise ValueError("Noto Sans Math needs an OpenType MATH table")
    return folder


def reference_state(recorder, root=ROOT):
    """Fingerprint reference files actually read or written by this LuaLaTeX job."""
    references = set()
    for line in recorder.read_text().splitlines():
        kind, separator, name = line.partition(" ")
        if separator and kind in ("INPUT", "OUTPUT"):
            path = Path(name)
            if not path.is_absolute():
                path = root / path
            if path.suffix in (".aux", ".toc", ".out"):
                references.add(path.resolve())
    if not references:
        raise ValueError("LuaLaTeX recorder contains no reference files")
    digest = hashlib.sha256()
    for path in sorted(references):
        digest.update(str(path).encode())
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.digest()


@contextmanager
def build_lock(build_dir):
    """Hold the OS file lock while any entry uses the shared auxiliary/cache tree."""
    with (build_dir / ".build.lock").open("a+b") as handle:
        handle.seek(0)
        if not handle.read(1):
            handle.write(b"\0")
            handle.flush()
        handle.seek(0)
        if sys.platform == "win32":
            import msvcrt
            import time

            while True:
                try:
                    msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                    break
                except OSError as error:
                    if error.errno not in {errno.EACCES, errno.EAGAIN, errno.EDEADLK}:
                        raise
                    time.sleep(0.1)
        else:
            import fcntl

            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        # Closing the handle releases the OS lock, including after a failed build.
        yield


def output_directory(entry):
    """Keep publication outputs in one predictable directory."""
    return ROOT / "build"



def build(entry=None):
    if entry is None:
        for current in PRIMARY_ENTRIES:
            build(current)
        return (ROOT / "build/main.pdf", ROOT / "build/lab-book.pdf")
    build_dir = output_directory(entry)
    build_dir.mkdir(parents=True, exist_ok=True)
    lock_dir = ROOT / "build"
    lock_dir.mkdir(parents=True, exist_ok=True)
    with build_lock(lock_dir):
        return _build_locked(entry)


def _build_locked(entry):
    validate(entry)
    fonts = check_fonts()
    build_dir = output_directory(entry)
    build_dir.mkdir(parents=True, exist_ok=True)
    for path, _ in sources(entry):
        (build_dir / path.relative_to(ROOT).parent).mkdir(parents=True, exist_ok=True)
    venv_bin = ROOT / "build/latex-venv" / ("Scripts" if os.name == "nt" else "bin")
    if not (venv_bin / "latexminted").exists():
        raise ValueError(
            "Create build/latex-venv and install tools/pygments plus latexminted==0.7.0; see docs/latex-publication.md"
        )
    tex_bin = Path("/Library/TeX/texbin")
    environment = dict(
        os.environ,
        PATH=os.pathsep.join([str(venv_bin), str(tex_bin), os.environ.get("PATH", "")]),
        MARS_HIGHLIGHT_MANIFEST=str(MANIFEST),
        MARS_FONT_DIR=str(fonts) + "/",
    )
    for key in ("TEXMFVAR", "TEXMFCONFIG", "TEXMFHOME", "TEXMFCACHE"):
        environment[key] = str(build_dir / key.lower())
        Path(environment[key]).mkdir(parents=True, exist_ok=True)
    engine = shutil.which("lualatex", path=environment["PATH"])
    if not engine:
        raise ValueError("LuaLaTeX is required")
    fingerprint = hashlib.sha256(
        MANIFEST.read_bytes()
        + b"".join(
            p.read_bytes()
            for p in sorted((ROOT / "tools/pygments").rglob("*.py"))
            if "__pycache__" not in str(p)
        )
    ).hexdigest()
    receipt = build_dir / "highlight-input.sha256"
    if not receipt.exists() or receipt.read_text() != fingerprint:
        shutil.rmtree(build_dir / "_minted", ignore_errors=True)
        receipt.write_text(fingerprint)
    previous = None
    stem = Path(entry).stem
    for iteration in range(1, 6):
        print(f"LuaLaTeX pass {iteration}: {entry}", flush=True)
        with (build_dir / f"{stem}-pass-{iteration}.log").open("w") as log:
            subprocess.run(
                [
                    engine,
                    "-recorder",
                    "-interaction=nonstopmode",
                    "-halt-on-error",
                    "-file-line-error",
                    "-output-directory=" + str(build_dir),
                    entry,
                ],
                cwd=ROOT,
                env=environment,
                stdout=log,
                stderr=subprocess.STDOUT,
                check=True,
            )
        state = reference_state(build_dir / f"{stem}.fls")
        if iteration >= 2 and state == previous:
            break
        previous = state
    else:
        raise ValueError("LaTeX references did not stabilize in five passes")
    log = (build_dir / (stem + ".log")).read_text()
    if any(
        marker in log
        for marker in (
            "Missing character:",
            "Overfull \\hbox",
            "Overfull \\vbox",
            "Float too large for page",
            "LaTeX Font Warning:",
        )
    ):
        raise ValueError(
            "Resolve missing glyphs, font substitutions, or overflowing content before accepting this PDF"
        )
    pdf = build_dir / (stem + ".pdf")
    text_tool = shutil.which("pdftotext")
    if not text_tool:
        raise ValueError("Install Poppler to verify the compiled text")
    text = subprocess.run(
        [text_tool, str(pdf), "-"], text=True, capture_output=True, check=True
    ).stdout
    if "<MINTED>" in text:
        raise ValueError("Minted placeholder remains; the PDF is incomplete")
    print(pdf)
    return pdf


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["validate", "export-input", "build"])
    parser.add_argument(
        "--entry",
        choices=list(PRIMARY_ENTRIES),
        default=None,
        help="Default: build both current books.",
    )
    args = parser.parse_args()
    try:
        if args.action == "validate":
            for entry in ([args.entry] if args.entry else PRIMARY_ENTRIES):
                validate(entry)
        elif args.action == "export-input":
            export_input()
        else:
            build(args.entry)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, str(error) + "\n")


if __name__ == "__main__":
    main()
