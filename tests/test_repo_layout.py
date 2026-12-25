"""Repository-root checks: one skills/ folder, twin files, rule files, standalone install."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pytest


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "skills/agent-slide-studio"
TWINS = ("workspace.station.json", "scripts/station_resolve.py", "LICENSE")
RULE_FILES = ("AGENTS.md", "GEMINI.md", ".claude/CLAUDE.md")


def clean_env() -> dict[str, str]:
    keys = ("SYSTEMROOT", "WINDIR", "PATH", "TEMP", "TMP", "TMPDIR")
    env = {key: os.environ[key] for key in keys if key in os.environ}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def broken_links(source: Path) -> list[str]:
    text = re.sub(r"```.*?```", "", source.read_text(encoding="utf-8"), flags=re.S)
    broken = []
    for target in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", text):
        parsed = urlsplit(target.strip().strip("<>"))
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        if not (source.parent / unquote(parsed.path)).exists():
            broken.append(f"{source.name} -> {target}")
    return broken


def rule_file_errors(root: Path) -> list[str]:
    errors = []
    if (root / "CLAUDE.md").exists():
        errors.append("CLAUDE.md ở gốc làm claude plugin validate --strict đỏ; dùng .claude/CLAUDE.md chứa @../AGENTS.md")
    dot_claude = root / ".claude" / "CLAUDE.md"
    if dot_claude.exists() and "@../AGENTS.md" not in dot_claude.read_text(encoding="utf-8").splitlines():
        errors.append(".claude/CLAUDE.md phải có dòng @../AGENTS.md (đường @import tính từ file chứa nó)")
    return errors


def test_exactly_one_skill_file_under_skills():
    found = [path.relative_to(ROOT).as_posix() for path in (ROOT / "skills").rglob("SKILL.md")]
    assert found == ["skills/agent-slide-studio/SKILL.md"]
    assert not (ROOT / "SKILL.md").exists()


@pytest.mark.parametrize("relative", TWINS)
def test_root_and_package_copies_are_byte_identical(relative):
    assert (ROOT / relative).read_bytes() == (PACKAGE / relative).read_bytes()


def test_rule_files_at_repository_root():
    assert all((ROOT / name).is_file() for name in RULE_FILES)
    assert rule_file_errors(ROOT) == []


def test_rule_file_check_rejects_bad_layout(tmp_path):
    (tmp_path / "CLAUDE.md").write_text("x\n", encoding="utf-8")
    (tmp_path / ".claude").mkdir()
    (tmp_path / ".claude/CLAUDE.md").write_text("x\n", encoding="utf-8")
    assert len(rule_file_errors(tmp_path)) == 2


def test_root_documents_have_no_broken_links():
    names = RULE_FILES + ("README.md", "README.vi.md", "INSTALL.md", "CHANGELOG.md", "NOTICE.md", "docs/README.md")
    assert [item for name in names for item in broken_links(ROOT / name)] == []


def test_rule_files_name_only_existing_paths():
    missing = []
    for name in RULE_FILES:
        text = (ROOT / name).read_text(encoding="utf-8")
        for token in re.findall(r"`([^`\n]+)`", text):
            for part in token.split():
                if part in ("adapters/", "agents/"):
                    continue  # AGENTS.md cấm tạo lại hai thư mục này
                if "/" in part and part.endswith(("/", ".md", ".py")) and not part.startswith(("~", "@")):
                    if not (ROOT / part).exists():
                        missing.append(f"{name}: {part}")
    assert missing == []


def test_checkout_without_opcos_finds_station_at_repository_root(tmp_path):
    checkout = tmp_path / "checkout"
    (checkout / ".git").mkdir(parents=True)
    (checkout / "scripts").mkdir()
    for relative in ("workspace.station.json", "scripts/station_resolve.py"):
        shutil.copyfile(ROOT / relative, checkout / relative)
    result = subprocess.run(
        [sys.executable, str(checkout / "scripts/station_resolve.py"), "slot", "decks", "--ensure"],
        env=clean_env(), capture_output=True, text=True, encoding="utf-8",
    )
    assert result.returncode == 0, result.stderr
    assert Path(result.stdout.strip()) == checkout / "workspaces/decks"
    skill = (PACKAGE / "SKILL.md").read_text(encoding="utf-8")
    assert "`scripts/station_resolve.py` ở gốc repo" in skill


def test_standalone_install_has_every_file_skill_md_points_to(tmp_path):
    result = subprocess.run(
        [sys.executable, str(PACKAGE / "scripts/install.py"), "--host", "claude",
         "--scope", "project", "--target", str(tmp_path / "project"), "--apply"],
        env=clean_env(), capture_output=True, text=True, encoding="utf-8",
    )
    assert result.returncode == 0, result.stdout + result.stderr
    installed = tmp_path / "project/.claude/skills/agent-slide-studio"
    skill = installed / "SKILL.md"
    assert broken_links(skill) == []
    referenced = set(re.findall(r"<SKILL_ROOT>/([\w./-]+)", skill.read_text(encoding="utf-8")))
    assert referenced
    assert [item for item in sorted(referenced) if not (installed / item).is_file()] == []
    for relative in TWINS + ("NOTICE.md", "manifest.json"):
        assert (installed / relative).is_file(), relative
    for relative in ("README.md", "INSTALL.md", "CHANGELOG.md"):
        assert not (installed / relative).exists(), relative


def test_plugin_manifests_point_to_skills_folder_with_one_version():
    package = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    assert plugin["skills"] == "./skills/"
    assert {package["version"], plugin["version"], market["plugins"][0]["version"]} == {"2.4.0"}


def test_old_gallery_address_redirects_to_new_gallery():
    page = ROOT / "02-references/gallery/index.html"
    target = "../../skills/agent-slide-studio/02-references/gallery/index.html"
    assert f"url={target}" in page.read_text(encoding="utf-8")
    assert (page.parent / target).is_file()


@pytest.mark.parametrize("name", ("README.md", "README.vi.md", "INSTALL.md", "CHANGELOG.md"))
def test_root_documents_have_no_bom(name):
    assert not (ROOT / name).read_bytes().startswith(b"\xef\xbb\xbf")


def plan_install(package: Path, *args: object) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(package / "scripts/install.py"), "--host", "claude", *map(str, args)],
        env=clean_env(), capture_output=True, text=True, encoding="utf-8",
    )


@pytest.mark.parametrize("args", (
    ("--scope", "project", "--target", ROOT),
    ("--scope", "project", "--target", ROOT / "docs"),
    ("--scope", "user", "--home", ROOT),
), ids=("root", "subfolder", "user-home"))
def test_installer_rejects_destination_inside_source_repository(args):
    # Không có --apply: lỗi thì cũng không ghi gì vào repo.
    result = plan_install(PACKAGE, *args)
    assert result.returncode == 2, result.stdout + result.stderr
    assert "repo nguồn" in result.stderr


def test_installer_accepts_destination_outside_source_repository(tmp_path):
    first = plan_install(PACKAGE, "--scope", "project", "--target", tmp_path / "one", "--apply")
    assert first.returncode == 0, first.stdout + first.stderr
    installed = tmp_path / "one/.claude/skills/agent-slide-studio"
    # Gói cài độc lập không có repo bao quanh: cài tiếp vào cạnh nó vẫn được.
    second = plan_install(installed, "--scope", "project", "--target", tmp_path / "one/two", "--apply")
    assert second.returncode == 0, second.stdout + second.stderr
