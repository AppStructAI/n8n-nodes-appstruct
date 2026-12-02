"""Build and validate the tutorial companion archive using the standard library."""

import csv
import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile


ROOT = Path(__file__).resolve().parents[1]
NAME = "appstruct-n8n-queue-practice-kit-20261202"
INPUT = ROOT / "queue-practice-kit"
NAMES = [
    "START-HERE.md", "SOURCE-URLS.md", "01-sample-queue-review.json",
    "02-appstruct-live-queue-review.json", "03-fictional-source-rows.json",
    "04-observed-live-review.csv", "05-english-captions.srt",
]


def main():
    files = {name: (INPUT / name).read_bytes() for name in NAMES}
    files["LICENSE.txt"] = (ROOT / "LICENSE.md").read_bytes()
    sample = json.loads(files["01-sample-queue-review.json"])
    live = json.loads(files["02-appstruct-live-queue-review.json"])
    common = {f"n8n-nodes-base.{kind}" for kind in ["manualTrigger", "set", "code", "convertToFile", "stickyNote"]}
    live_extra = {f"n8n-nodes-base.{kind}" for kind in ["scheduleTrigger", "if", "emailSend"]}
    live_extra.add("n8n-nodes-appstruct.appStruct")
    for workflow, allowed in [(sample, common), (live, common | live_extra)]:
        assert workflow["active"] is False
        assert not workflow.get("pinData") and not workflow.get("staticData")
        for node in workflow["nodes"]:
            assert not node.get("credentials"), "Unexpected credential reference"
            assert node["type"] in allowed, "Unexpected node type"
            if node["type"] == "n8n-nodes-base.scheduleTrigger":
                assert node.get("disabled") is True
            if node["type"] == "n8n-nodes-appstruct.appStruct":
                assert node["parameters"]["resource"] == "record"
                assert node["parameters"]["operation"] == "getMany"
    config = json.loads(next(n for n in live["nodes"] if n["name"] == "Configure review")["parameters"]["jsonOutput"])
    assert config["notify"] is False
    assert not any(config[k] for k in ["projectId", "tableName", "fromEmail", "toEmail"])
    assert config["limit"] == 2000
    assert sum(n["type"] != "n8n-nodes-base.stickyNote" for n in sample["nodes"]) == 5
    assert sum(n["type"] != "n8n-nodes-base.stickyNote" for n in live["nodes"]) == 10
    rows = list(csv.DictReader(io.StringIO(files["04-observed-live-review.csv"].decode("utf-8-sig"))))
    assert len(rows) == 7 and rows[0]["row_type"] == "summary"
    assert [rows[0][k] for k in ["total_rows", "review_rows", "clean_rows"]] == ["6", "4", "2"]
    assert len([r for r in rows if r["row_type"] == "request"]) == 6
    assert len(json.loads(files["03-fictional-source-rows.json"])["rows"]) == 6
    files["SHA256SUMS.txt"] = "".join(
        f"{hashlib.sha256(data).hexdigest()}  {name}\n"
        for name, data in sorted(files.items())
    ).encode()
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts" / f"{NAME}.zip"
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(files.items()):
            entry = zipfile.ZipInfo(f"{NAME}/{name}", date_time=(2026, 12, 2, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data)
    with zipfile.ZipFile(output) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist()) == 9
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_suffix(output.suffix + ".sha256").write_text(f"{digest}  {output.name}\n")
    print(json.dumps({"archive": str(output), "bytes": output.stat().st_size,
                      "sha256": digest, "files": list(files), "sample_executable_nodes": 5,
                      "live_executable_nodes": 10, "credentials": False,
                      "notify": False, "schedule_disabled": True}))


if __name__ == "__main__":
    main()
