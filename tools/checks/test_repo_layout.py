"""M0-05: the public SDK repository has its licences, community files and folders."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

FILES = ["LICENSE", "woocommerce/LICENSE", "README.md", "CONTRIBUTING.md", "SECURITY.md",
         "THIRD_PARTY_NOTICES.md", ".github/CODEOWNERS", ".github/workflows/ci.yml",
         ".github/pull_request_template.md", "CLAUDE.md"]
FOLDERS = ["core", "snippet", "js", "edge", "node", "php", "python", "woocommerce", "spec"]


def test_required_files_exist():
    assert [f for f in FILES if not (ROOT / f).is_file()] == []


def test_blueprint_folders_exist():
    assert [d for d in FOLDERS if not (ROOT / d).is_dir()] == []


def test_root_is_mit_and_woocommerce_is_gpl():
    assert "MIT License" in (ROOT / "LICENSE").read_text()
    assert "GNU GENERAL PUBLIC LICENSE" in (ROOT / "woocommerce/LICENSE").read_text()


def test_codeowners_requires_muhammad():
    assert "* @hamoly" in (ROOT / ".github/CODEOWNERS").read_text()
