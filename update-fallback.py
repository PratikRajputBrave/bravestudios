import json
from pathlib import Path

root = Path(__file__).resolve().parent
data = {
    key: json.loads((root / "data" / f"{key}.json").read_text(encoding="utf-8"))
    for key in ("projects", "team")
}

for key in ("projects", "team"):
    ids = [item["id"] for item in data[key]]
    if len(ids) != len(set(ids)):
        raise ValueError(f"Duplicate ID in {key}.json")

member_ids = {member["id"] for member in data["team"]}
for project in data["projects"]:
    unknown = set(project.get("creatorIds", [])) - member_ids
    if unknown:
        raise ValueError(f"{project['id']}: unknown creator IDs {sorted(unknown)}")

(root / "js" / "fallback-data.js").write_text(
    "window.BRAVE_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n",
    encoding="utf-8",
)
