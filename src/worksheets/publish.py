"""Copy the built sheet PDFs to the shared Google Drive worksheets folder.

Destination comes from GDRIVE_WORKSHEETS_DIR (environment or the git-ignored .env, see
.env.example). It may be a path on this machine (a mount) or, on WSL where the drive is only
mounted on the Windows side, a Windows path such as G:\\My Drive\\...: if WSL has that drive mounted (wslpath -u) it is
copied directly, otherwise via powershell.exe.
Copying is idempotent: existing files are overwritten with the same content.
With sheet names as arguments (`publish-sheets connecting-thonny`) only those PDFs are copied, so a sheet
can go out without re-publishing others that have local changes nobody has reviewed yet.
Sheets with `draft: true` in their front matter are never published: a bare run skips them, and naming
one is an error (remove the flag when the sheet is ready).
"""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

from .build import FRONT_MATTER
from .config import OUTPUT, REPO

ENV_VAR = "GDRIVE_WORKSHEETS_DIR"
WINDOWS_PATH = re.compile(r"^[A-Za-z]:[\\/]")


def read_dotenv(path):
    """KEY=value lines; blanks and # comments ignored; surrounding quotes stripped."""
    values = {}
    if path.exists():
        for line in path.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, value = line.partition("=")
                values[key.strip()] = value.strip().strip("'\"")
    return values


def destination():
    dest = os.environ.get(ENV_VAR) or read_dotenv(REPO / ".env").get(ENV_VAR)
    if not dest:
        sys.exit(f"{ENV_VAR} is not set: copy .env.example to .env and fill it in")
    return dest


def copy_local(pdfs, dest):
    dest = Path(dest)
    if not dest.is_dir():
        sys.exit(f"{dest} is not a directory (is the drive mounted?)")
    for pdf in pdfs:
        # copyfile, not copy2: copying xattrs/mtime fails with an I/O error from the Nextcloud (~/nc) mount
        shutil.copyfile(pdf, dest / pdf.name)


def mounted_path(dest):
    """The WSL path of a Windows-style destination, or dest unchanged when it can't be translated."""
    if not WINDOWS_PATH.match(dest):
        return dest
    try:
        return subprocess.check_output(["wslpath", "-u", dest], text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        return dest


def _ps_quote(text):
    return "'" + text.replace("'", "''") + "'"


def copy_via_powershell(pdfs, dest):
    """For a Windows-side destination that WSL has not mounted."""
    sources = ",".join(_ps_quote(subprocess.check_output(["wslpath", "-w", str(p)], text=True).strip())
                       for p in pdfs)
    script = (f"$d = {_ps_quote(dest)}; if (-not (Test-Path -LiteralPath $d)) {{ throw \"no such folder: $d\" }}; "
              f"Copy-Item -LiteralPath {sources} -Destination $d -Force")
    # cwd on C: because powershell warns about (and can break on) a UNC working directory
    subprocess.run(["powershell.exe", "-NoProfile", "-Command", script], check=True, cwd="/mnt/c")


def is_draft(name):
    """True when sheets/<name>.md has `draft: true`; a PDF with no source sheet counts as published."""
    sheet = REPO / "sheets" / f"{name}.md"
    if not sheet.exists():
        return False
    match = FRONT_MATTER.match(sheet.read_text())
    return bool(match and yaml.safe_load(match.group(1)).get("draft"))


def main():
    names = sys.argv[1:]
    drafts = [name for name in names if is_draft(name)]
    if drafts:
        sys.exit(f"{', '.join(drafts)} is a draft (draft: true in its front matter): not publishing")
    pdfs = [OUTPUT / f"{name}.pdf" for name in names] if names else sorted(OUTPUT.glob("*.pdf"))
    pdfs = [pdf for pdf in pdfs if not is_draft(pdf.stem)]
    missing = [p for p in pdfs if not p.exists()]
    if missing or not pdfs:
        sys.exit(f"no PDF for {', '.join(p.name for p in missing) or 'anything'} in {OUTPUT}; run build-sheet first")
    dest = destination()
    local = mounted_path(dest)
    # a mounted/local path wins; otherwise a Windows-style path is handed to powershell
    if Path(local).is_dir() or not WINDOWS_PATH.match(dest):
        copy_local(pdfs, local)
    else:
        copy_via_powershell(pdfs, dest)
    print(f"copied {len(pdfs)} sheet(s) to {dest}: " + ", ".join(p.name for p in pdfs))


if __name__ == "__main__":
    main()
