from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bonus_qc import build_rows, main


def test_bonus_flags_empty_child_seat_and_pose_scope(tmp_path: Path):
    xml = tmp_path / "a.xml"
    xml.write_text(
        """<annotations><image name='a.jpg' width='100' height='100'>
        <box label='child_seat'><attribute name='seat'>S3</attribute></box>
        <skeleton label='person'>
          <points label='1' outside='0' occluded='0' points='1,1'/>
          <points label='2' outside='0' occluded='0' points='1,1'/>
          <points label='3' outside='0' occluded='0' points='1,1'/>
        </skeleton></image></annotations>""",
        encoding="utf-8",
    )
    rows = build_rows(xml)
    assert rows[0]["review_status"] == "REVIEW"
    assert "empty_child_seat" in rows[0]["warnings"]
    assert "UNCERTAIN_SCOPE" in rows[0]["warnings"]
    assert main(["--input", str(xml), "--out", str(tmp_path / "out")]) == 0
    assert (tmp_path / "out" / "review_checklist.csv").exists()
    assert (tmp_path / "out" / "review_checklist.html").exists()
