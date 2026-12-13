"""GPL code may live only in woocommerce/ (the WordPress plugin). Everything else is MIT."""
from __future__ import annotations

import re
import subprocess
import sys

GPL = re.compile(r"SPDX-License-Identifier:\s*(?:A?GPL|LGPL)|GNU (?:Affero |Lesser )?General Public License", re.I)
ALLOWED = ("woocommerce/",)
SKIP = ("tools/checks/",)


def scan_text(text: str, path: str) -> list[tuple[str, int]]:
    if path.startswith(ALLOWED) or path.startswith(SKIP):
        return []
    return [(path, n) for n, line in enumerate(text.splitlines(), 1) if GPL.search(line)]


def main() -> int:
    files = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout.split()
    hits = []
    for f in files:
        try:
            hits += scan_text(open(f, errors="ignore").read(), f)
        except (IsADirectoryError, FileNotFoundError):
            pass
    for path, n in hits:
        print(f"{path}:{n}: GPL text outside woocommerce/")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
