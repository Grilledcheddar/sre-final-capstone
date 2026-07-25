from pathlib import Path
import re
import subprocess

import yaml


ROOT = Path(__file__).resolve().parents[1]
MODULE_FILES = {
    "lesson.md",
    "lab.md",
    "challenge.md",
    "solution.md",
    "quiz.md",
    "troubleshooting.md",
    "agent-notes.md",
}
OTHER_LIVE_PORTS = set(range(8010, 8041))


def read(relative_path: str) -> str:
    return (ROOT / relative_path).read_text(encoding="utf-8")


def nav_targets(items):
    for item in items:
        if isinstance(item, str):
            yield item
        elif isinstance(item, dict):
            for value in item.values():
                if isinstance(value, str):
                    yield value
                elif isinstance(value, list):
                    yield from nav_targets(value)


def test_site_shell_exists():
    for relative_path in (
        "mkdocs.yml",
        "docs/index.md",
        "scripts/start-site.sh",
        "scripts/check-site.sh",
    ):
        assert (ROOT / relative_path).is_file(), f"missing {relative_path}"


def test_nav_targets_resolve_inside_docs():
    config = yaml.safe_load(read("mkdocs.yml"))
    docs_dir = ROOT / config.get("docs_dir", "docs")
    targets = list(nav_targets(config["nav"]))
    assert targets
    for target in targets:
        assert not target.startswith(("http://", "https://"))
        assert (docs_dir / target).is_file(), f"nav target does not resolve: {target}"


def test_source_modules_and_mirror_match():
    source = ROOT / "modules"
    mirror = ROOT / "docs" / "modules"
    assert source.is_dir()
    assert mirror.is_dir()
    source_files = {
        path.relative_to(source): path.read_bytes() for path in source.rglob("*.md")
    }
    mirror_files = {
        path.relative_to(mirror): path.read_bytes() for path in mirror.rglob("*.md")
    }
    assert len({path.parts[0] for path in source_files}) == 14
    assert source_files == mirror_files
    for module in source.iterdir():
        if module.is_dir():
            assert MODULE_FILES == {
                path.name for path in module.iterdir() if path.is_file()
            }


def test_start_script_uses_only_port_8041():
    script = read("scripts/start-site.sh")
    assert "python" in script
    assert "mkdocs serve --dev-addr 0.0.0.0:8041" in script
    ports = {int(port) for port in re.findall(r"(?<!\d)(80\d{2})(?!\d)", script)}
    assert ports == {8041}
    assert not ports.intersection(OTHER_LIVE_PORTS)


def test_check_script_runs_required_validation():
    script = read("scripts/check-site.sh")
    assert "mkdocs build --strict" in script
    assert "-m pytest" in script


def test_claude_is_not_required_or_staged():
    site_files = [
        read("mkdocs.yml"),
        read("docs/index.md"),
        read("scripts/start-site.sh"),
        read("scripts/check-site.sh"),
    ]
    assert all(".claude" not in content.lower() for content in site_files)
    staged = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--", ".claude"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    assert not staged.stdout.strip()


def test_course_structure_declares_synthetic_safety_boundary():
    index = read("docs/index.md").lower()
    for phrase in (
        "fictional or synthetic",
        "defensive and review-oriented",
        "do not use real credentials",
        "production systems",
        "destructive cleanup",
        "restart real services",
    ):
        assert phrase in index
