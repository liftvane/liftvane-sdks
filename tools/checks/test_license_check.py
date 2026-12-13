"""GPL code may live only in woocommerce/; everything else stays MIT."""
from tools.checks.license_check import scan_text

GPL = "SPDX-License-Identifier: " + "GPL-2.0-or-later"
GPL_PROSE = "under the terms of the GNU General " + "Public License"


def test_flags_gpl_spdx_outside_woocommerce():
    assert scan_text(f"// {GPL}\n", "core/src/x.ts") == [("core/src/x.ts", 1)]


def test_flags_gpl_prose_outside_woocommerce():
    assert scan_text(f"# {GPL_PROSE}\n", "python/src/x.py") == [("python/src/x.py", 1)]


def test_allows_gpl_inside_woocommerce():
    assert scan_text(f"<?php // {GPL}\n", "woocommerce/liftvane.php") == []


def test_allows_mit():
    assert scan_text("// SPDX-License-Identifier: MIT\n", "core/src/x.ts") == []
