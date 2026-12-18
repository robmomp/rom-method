"""Build the Claude plugin, individual skill ZIPs and standalone chat guides."""
from collections import deque
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import re

repo = Path(__file__).resolve().parent
skills = repo / "skills"
local_link = re.compile(r"\]\(([\w./-]+\.md)\)")


def anchor(path):
    return path.with_suffix("").as_posix().replace("/", "-").lower()


def package(skill, output, plugin):
    # Include only reachable guides and the calculators they name.
    pending = deque([Path("SKILL.md")])
    pages = {}
    scripts = set()
    while pending:
        path = pending.popleft()
        if path in pages:
            continue
        text = (skill / path).read_text(encoding="utf-8")

        def link(match):
            target = (skill / path.parent / match[1]).resolve().relative_to(skill)
            pending.append(target)
            return f"](#{anchor(target)})"

        pages[path] = local_link.sub(link, text)
        for script in re.findall(r"python3 (scripts/[\w-]+\.py)", text):
            scripts.add((skill / script).resolve().relative_to(skill))

    with ZipFile(output / f"{skill.name}.zip", "w", ZIP_DEFLATED) as archive:
        for path in [*pages, *sorted(scripts)]:
            member = skill.name + "/" + path.as_posix()
            archive.write(skill / path, member)
            plugin.write(skill / path, "skills/" + member)

    # Chat attachments have no file tree or executable helpers.
    body = pages.pop(Path("SKILL.md")).split("\n---\n", 1)[1].strip()
    if scripts:
        heading, content = body.split("\n", 1)
        body = f"{heading}\n\nUse the formulas here. The optional Python calculator is in the ZIP.\n{content}"
    sections = [body]
    for path, text in pages.items():
        sections.append(f'<a id="{anchor(path)}"></a>\n\n{text.strip()}')
    (output / f"{skill.name}-guide.md").write_text("\n\n---\n\n".join(sections) + "\n", encoding="utf-8")


if __name__ == "__main__":
    output = Path("dist")
    output.mkdir(exist_ok=True)
    bundle = output / "rom-method-plugin.zip"
    with ZipFile(bundle, "w", ZIP_DEFLATED) as plugin:
        manifest = ".claude-plugin/plugin.json"
        plugin.write(repo / manifest, manifest)
        for entry in sorted(skills.glob("*/SKILL.md")):
            package(entry.parent, output, plugin)
            print(f"Created {output / entry.parent.name}.zip and {output / entry.parent.name}-guide.md")
    print(f"Created {bundle}")
