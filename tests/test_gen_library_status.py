"""gen_library_status.py corrects library.json's `populated` flags.

It must turn the flag on for text a reader can open, and leave it off for a
file that merely counts as non-empty. interlink.yml runs it on every library
change and commits the result, so a wrong flag here lands on main unattended.
"""
import json
import subprocess
import sys
from pathlib import Path

TOOL = Path(__file__).resolve().parent.parent / "tools/gen_library_status.py"


def test_flags_only_what_a_reader_can_open(tmp_path):
    files = {
        "data/a/text/data.json": {"items": [{"id": "1", "text": "x"}]},
        "data/a/lookup/data.json": {"schema": "vedanga_chandas_vrutta_database",
                                    "vruttas": [{"name": "x"}], "sama": {"x": 1}},
    }
    # The real lookup file is the case that went wrong; use it as it is.
    real = TOOL.parent.parent / "data/vedanga/chandas/data.json"
    if real.is_file():
        files["data/a/lookup/data.json"] = json.loads(real.read_text(encoding="utf-8"))
    for rel, doc in files.items():
        p = tmp_path / rel
        p.parent.mkdir(parents=True)
        p.write_text(json.dumps(doc), encoding="utf-8")
    (tmp_path / "admin/config").mkdir(parents=True)
    (tmp_path / "data/taxonomy.json").write_text(json.dumps({"a": {"text": {}, "lookup": {}}}))
    (tmp_path / "data/library.json").write_text(json.dumps(
        {"granthas": [{"path": p, "populated": False} for p in files]}))

    subprocess.run([sys.executable, str(TOOL)], cwd=tmp_path, check=True, capture_output=True)

    lib = json.loads((tmp_path / "data/library.json").read_text())
    assert {g["path"]: g["populated"] for g in lib["granthas"]} == {
        "data/a/text/data.json": True, "data/a/lookup/data.json": False}
