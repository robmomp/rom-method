"""Check local references and exercise installation in a disposable home."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import re
import subprocess
import sys
from zipfile import ZipFile

repo = Path(__file__).resolve().parent
skills = [repo / "skills" / name for name in ("rom", "rom-standardise", "rom-break-even", "rom-queue", "rom-cash-cycle", "rom-org", "rom-cadence")]
shortcut = re.compile(r"\$rom\b")
for doc in repo.rglob("*.md"):
    if repo / "dist" in doc.parents:
        continue
    text = doc.read_text(encoding="utf-8")
    assert not shortcut.search(text), f"Use plain language in {doc}"
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if link.startswith(("https://", "#")):
            continue
        target = (doc.parent / link.split("#")[0]).resolve()
        assert target.is_file(), (doc, target)
        for package in skills:
            if package in doc.parents:
                assert package in target.parents, target

# Check the actual deliverables without relying on vendor metadata or a project.
with TemporaryDirectory(prefix="rom packages ") as work:
    subprocess.run([sys.executable, str(repo / "package_skills.py")], cwd=work, check=True)
    output = Path(work) / "dist"
    manifest = ".claude-plugin/plugin.json"
    plugin_files = {manifest: repo / manifest}
    for package in skills:
        name = package.name
        entry = (package / "SKILL.md").read_text()
        metadata, body = entry.split("\n---\n", 1)
        assert metadata.startswith("---\n") and f"name: {name}" in metadata.splitlines(), package
        assert re.search(r"^description: \S.{0,1023}$", metadata, re.M), package
        expected = {p.relative_to(package.parent).as_posix(): p
                    for pattern in ("*.md", "scripts/*.py") for p in package.rglob(pattern)}
        with ZipFile(output / f"{name}.zip") as archive:
            assert set(archive.namelist()) == set(expected), (name, set(archive.namelist()) ^ set(expected))
            for member, source in expected.items():
                assert archive.read(member) == source.read_bytes(), member
                plugin_files["skills/" + member] = source
        guide = (output / f"{name}-guide.md").read_text()
        assert guide.startswith(body.strip().splitlines()[0]), name
        links = re.findall(r"\]\(([^)]+)\)", guide)
        anchors = re.findall(r'<a id="([^"]+)"></a>', guide)
        assert len(set(anchors)) == len(anchors) == len(list(package.rglob("*.md"))) - 1, name
        assert {link for link in links if not link.startswith("https://")} == {"#" + a for a in anchors}, name

    # Claude discovers each skill directly under skills/ in the plugin archive.
    with ZipFile(output / "rom-method-plugin.zip") as plugin:
        assert sorted(plugin.namelist()) == sorted(plugin_files), plugin.namelist()
        assert json.loads(plugin.read(manifest))["name"] == "rom-method"
        for member, source in plugin_files.items():
            assert plugin.read(member) == source.read_bytes(), member
print("Verified the Claude plugin, standalone guides, internal links and individual ZIPs.")

skill = skills[0]
# Require each selection to pair a sourced note with its actual installed tool.
library = skill / "foundations"
notes = set(library.glob("*.md")) - {library / "README.md", library / "references.md"}
tools = set((skill / "frameworks").glob("*.md"))
selector = (library / "README.md").read_text()
def sources(page):
    return set(re.findall(r"\]\((https://[^)]+)\)", page.read_text()))

registered = sources(library / "references.md")
used = set()
mapped = set()
for note in notes:
    rows = [row for row in selector.splitlines() if f"]({note.name})" in row]
    assert len(rows) == 1 and sources(note), note
    used.update(sources(note))
    targets = {t for t in tools if f"](../frameworks/{t.name})" in rows[0]}
    assert len(targets) == 1, rows
    target = targets.pop()
    assert f"](../frameworks/{target.name})" in note.read_text(), note
    mapped.add(target)
assert registered == used and used, registered ^ used
assert tools == mapped and tools, tools ^ mapped
print(f"Verified {len(notes)} method routes, {len(mapped)} tools and {len(used)} registered sources.")

with TemporaryDirectory(prefix="rom test ") as home:
    for skill in skills:
        flags = {"rom": [], "rom-standardise": ["--standards"], "rom-break-even": ["--break-even"], "rom-queue": ["--queue"], "rom-cash-cycle": ["--cash-cycle"], "rom-org": ["--org"], "rom-cadence": ["--cadence"]}[skill.name]
        def install(*args, status=0):
            run = subprocess.run(["sh", str(repo / "install.sh"), *flags, *args],
                                 cwd=home, env=dict(os.environ, HOME=home),
                                 capture_output=True, text=True)
            assert run.returncode == status, run.stderr
            assert not shortcut.search(run.stdout), run.stdout

        dest = Path(home) / ".agents/skills" / skill.name
        install()
        install()
        (dest / "local.md").write_text("retain me")
        install(status=1)
        assert (dest / "local.md").exists()
        install("--update")
        assert next(Path(home).glob(f".agents/rom-backups/*/{skill.name}/local.md")).read_text() == "retain me"
        subprocess.run(["diff", "-qr", str(skill), str(dest)], check=True)
        dest.rename(dest.with_name(skill.name + "-original"))
        dest.symlink_to(dest.with_name(skill.name + "-original"))
        install("--update", status=1)
        dest.unlink()
        dest.with_name(skill.name + "-original").rename(dest)
    for skill in skills:
        subprocess.run(["diff", "-qr", str(skill), str(Path(home) / ".agents/skills" / skill.name)], check=True)
print("All seven skills passed link, coverage, installation, conflict, backup, update, symlink and coexistence checks.")

# Check the queue calculator against single-server and pooled analytic cases.
from math import isclose
from runpy import run_path

estimate = run_path(str(repo / "skills/rom-queue/scripts/wait.py"))["estimate"]
for rate, workers, cv, expected in [(0, 1, 1, 0), (3, 1, 1, 18), (4, 1, 1, 48),
                                    (4, 1, 0, 24), (5, 2, 1, 4)]:
    result = estimate(rate, 12, workers, cv, 1)
    assert isclose(result["wait_minutes"], expected)
    assert isclose(result["jobs_waiting"], rate * expected / 60)
    assert isclose(result["total_minutes"], expected + 12)
for rate in (5, 6):
    assert "wait_minutes" not in estimate(rate, 12, 1, 1, 1)
print("Verified queue estimates and saturation handling.")

forecast = run_path(str(repo / "skills/rom-cash-cycle/scripts/cash.py"))["forecast"]
steady = forecast(500, 3000, 0, 40, 900, 15, 20, 10)
assert steady[0]["working_capital"] == 2300 and steady[-1]["cash"] == 4100
delayed = forecast(0, 3000, 10, 20, 500, 0, 45, 0)
assert delayed[0]["profit"] == 160 and delayed[0]["cash"] == -140
assert delayed[1]["receipts"] == 3150
assert forecast(0, 3000, 0, 20, 600, 0, 0, 30)[0]["working_capital"] == -2400
print("Verified cash timing, profit and operating working capital.")
