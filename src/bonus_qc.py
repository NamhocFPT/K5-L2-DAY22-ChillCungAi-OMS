"""Day 22 bonus: generate a visual-review checklist from CVAT XML.

This intentionally complements (rather than replaces) oms_lab.check: it
turns annotation facts into an image-by-image checklist for a human reviewer.
"""
from __future__ import annotations

import argparse
import csv
import html
import xml.etree.ElementTree as ET
from pathlib import Path


def _attrs(node: ET.Element) -> dict[str, str]:
    return {a.get("name", ""): (a.text or "") for a in node.findall("attribute")}


def _pose_scope(skeleton: ET.Element) -> tuple[str, int]:
    visible = sum(1 for p in skeleton.findall("points") if p.get("outside") != "1" and p.get("occluded") != "1")
    return ("IN_SCOPE" if visible >= 6 else "UNCERTAIN_SCOPE", visible)


def build_rows(xml_path: str | Path, pose_path: str | Path | None = None) -> list[dict[str, str]]:
    root = ET.parse(xml_path).getroot()
    pose_by_name: dict[str, list[ET.Element]] = {}
    if pose_path:
        pose_root = ET.parse(pose_path).getroot()
        pose_by_name = {im.get("name", ""): im.findall("skeleton") for im in pose_root.findall("image")}
    rows: list[dict[str, str]] = []
    for image in root.findall("image"):
        name = image.get("name", "")
        boxes = image.findall("box")
        people = [b for b in boxes if b.get("label") == "person"]
        seats = [b for b in boxes if b.get("label") == "child_seat"]
        child_people = [b for b in people if _attrs(b).get("age") == "child"]
        warnings: list[str] = []
        if any(_attrs(p).get("age") == "child" and _attrs(p).get("can_review") != "true" for p in people):
            warnings.append("child_can_review_false: confirm age evidence")
        seat_values = {_attrs(s).get("seat") for s in seats}
        child_seat_without_child = [s for s in seats if _attrs(s).get("seat") not in {_attrs(p).get("seat") for p in child_people}]
        if child_seat_without_child:
            warnings.append("empty_child_seat: confirm seat is genuinely empty")
        pose_nodes = pose_by_name.get(name, image.findall("skeleton"))
        for pose in pose_nodes:
            scope, visible = _pose_scope(pose)
            if scope != "IN_SCOPE":
                warnings.append(f"pose_scope: {scope} ({visible} visible points)")
        rows.append({
            "image": name,
            "person_count": str(len(people)),
            "child_count": str(len(child_people)),
            "child_seat_count": str(len(seats)),
            "pose_count": str(len(pose_nodes)),
            "review_status": "REVIEW" if warnings else "PASS",
            "warnings": " | ".join(warnings),
        })
    return rows


def write_outputs(rows: list[dict[str, str]], out_dir: str | Path) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0]) if rows else ["image", "person_count", "child_count", "child_seat_count", "pose_count", "review_status", "warnings"]
    with (out / "review_checklist.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    body = "".join(
        f"<tr><td>{html.escape(r['image'])}</td><td>{r['person_count']}</td><td>{r['child_count']}</td>"
        f"<td>{r['child_seat_count']}</td><td>{r['pose_count']}</td><td>{html.escape(r['review_status'])}</td>"
        f"<td>{html.escape(r['warnings'])}</td></tr>" for r in rows
    )
    (out / "review_checklist.html").write_text(
        "<html><meta charset='utf-8'><title>Day 22 review checklist</title>"
        "<style>table{border-collapse:collapse}td,th{border:1px solid #aaa;padding:6px}</style>"
        "<h1>Day 22 human review checklist</h1><table><tr><th>Image</th><th>Persons</th>"
        "<th>Children</th><th>Child seats</th><th>Poses</th><th>Status</th><th>Warnings</th></tr>"
        f"{body}</table></html>", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Create a Day 22 human-review checklist from CVAT XML")
    parser.add_argument("--input", required=True, help="CVAT XML file")
    parser.add_argument("--pose", help="Optional CVAT pose XML file")
    parser.add_argument("--out", required=True, help="Output directory")
    args = parser.parse_args(argv)
    rows = build_rows(args.input, args.pose)
    write_outputs(rows, args.out)
    print(f"reviewed {len(rows)} images -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
