"""Offline checks for GitHub links, game data and local art."""

import json
import re
from pathlib import Path
from xml.etree import ElementTree

readme = Path("README.md").read_text(encoding="utf8")
world = json.loads(Path("data/world.json").read_text(encoding="utf8"))
snapshot = json.loads(Path("data/activity.json").read_text(encoding="utf8"))
names = {r[0] for r in snapshot["repos"]}
anchors = {
    re.sub(r"[^\w -]", "", s.lower()).replace(" ", "-")
    for s in re.findall(r"^#+ (.+)$", readme, re.MULTILINE)
}
targets = re.findall(r'\]\(([^)]+)\)|(?:src|srcset)="([^"]+)"', readme)
for first, second in targets:
    path = first or second
    if path.startswith("#"):
        assert path[1:] in anchors, path
    elif path.startswith("https://github.com/Namanau9/"):
        assert path.split("/")[4] in names, path
    elif not path.startswith(("https://", "mailto:")):
        assert Path(path).is_file(), path
for asset in Path("docs/art").iterdir():
    assert str(asset.as_posix()) in readme, asset
    if asset.suffix == ".svg":
        root = ElementTree.parse(asset).getroot()
        assert not root.findall(".//{*}script")
    else:
        assert asset.read_bytes().startswith(b"\xff\xd8"), asset
for src in re.findall(
    r'(?:src|href)="([^"]+)"', Path("docs/index.html").read_text(encoding="utf8")
):
    assert src.startswith("https://") or (Path("docs") / src).is_file(), src
assert len(world["projects"]) == 7 and len(world["places"]) == 10
assert re.fullmatch("[0-4]{364,371}", snapshot["levels"])
assert len(set(world["links"])) == 10
assert readme.count("<details>") == readme.count("</details>")
print(f"{len(targets)} references checked across {len(anchors)} destinations")
