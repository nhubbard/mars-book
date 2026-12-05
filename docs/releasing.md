# Release and confidentiality policy

The public mars-book repository is publishable student material. The private mars-book-instructor repository contains solutions, answer keys, private cases, instructor archives and teaching notes. Keep histories, remotes and outputs separate; do not import private content into public Git history. Never upload instructor archives as public release or workflow artifacts. Review code, metadata, screenshots, fixtures and exports for disclosure.

Build student archives from explicit allowlists and retain deterministic export behavior. Instructor distributions pin the exact public package version and content digest and record actual MARS CLI build identity. Public builds must not require private secrets or a private checkout. Preserve package IDs and compatible release bindings. Test reference, alternative and deliberate fault against applicable public/private checks. Verify affected native publications and real capture evidence. Confirm licenses explicitly before release; do not assume the original draft's pending status is resolved. Confirm remote visibility when creating or changing remotes. Distribute instructor artifacts only via an author-approved private channel.

Keep historical release receipts immutable as evidence. Use current tools and paths rather than historical command examples when the repository has moved.

## Current build and distribution

From the public root run `python3 tools/book.py build`, `python3 tools/course.py validate`, and `python3 tools/course.py build`. Outputs are `build/main.pdf`, `build/lab-book.pdf` and `build/student-course.zip`. Individual packages use `tools/course.py validate --package ID` and `tools/course.py build --package ID`. See the private repository's README for `tools/verify.py` and `tools/distribute.py` and the optional pinned CLI/JDK regression. Never push or publish as part of local validation.
