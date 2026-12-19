import json
from pathlib import Path

import pytest

from src.youtube_study import cli, library
from src.youtube_study.models import VideoMetadata


@pytest.fixture
def index(tmp_path: Path) -> Path:
    path = tmp_path / "library.json"
    entries = [{"id": key, "path": f"videos/{key}", "extra": 42} for key in ("abc", "other")]
    path.write_text(json.dumps({"videos": entries, "metadata": "keep"}))
    return path


def test_legacy_defaults_do_not_write(index, capsys):
    original = index.read_bytes()
    entry = library.get_video(index, "abc")
    assert entry["status"] == "pending" and entry["concepts"] == []
    for args in (["list"], ["show", "abc"]):
        assert cli.run([*args, "--out", str(index.parent / "videos")]) == 0
        assert "Estado: pendiente" in capsys.readouterr().out
    assert index.read_bytes() == original


def test_status_changes_only_selected_field(index, capsys):
    expected = json.loads(index.read_text())
    out = str(index.parent / "videos")
    for status, label in [("in_progress", "en estudio"), ("completed", "completado"), ("pending", "pendiente")]:
        assert cli.run(["status", "abc", status, "--out", out]) == 0
        assert label in capsys.readouterr().out
        expected["videos"][0]["status"] = status
        assert json.loads(index.read_text()) == expected
        cli.run(["show", "abc", "--out", out])
        assert f"Estado: {label}" in capsys.readouterr().out


def test_status_survives_upsert_and_rebuild(index):
    folder = index.parent / "videos/abc"
    folder.mkdir(parents=True)
    (folder / "info.json").write_text(json.dumps({"id": "abc", "title": "Demo"}))
    data = json.loads(index.read_text())
    data["videos"][0]["concepts"] = ["red local"]
    index.write_text(json.dumps(data))
    library.set_video_status(index, "abc", "completed")
    updated = library.upsert_video(index, VideoMetadata("abc", "Demo"), folder, [])
    assert updated["status"] == "completed"
    assert library.rebuild_library(index, folder.parent).rebuilt == 1
    entry = library.get_video(index, "abc")
    assert entry["status"] == "completed" and entry["concepts"] == ["red local"]


@pytest.mark.parametrize("bad", [{"status": "unknown"}, {"status": None}, {"concepts": [42]}, {"concepts": "abc"}])
def test_invalid_entries_block_status_write(index, bad):
    data = json.loads(index.read_text())
    data["videos"][1].update(bad)
    index.write_text(json.dumps(data))
    original = index.read_bytes()
    with pytest.raises(library.InvalidLibraryError, match="rebuild-library"):
        library.set_video_status(index, "abc", "completed")
    assert index.read_bytes() == original


def test_invalid_status_or_missing_video_does_not_write(index):
    original = index.read_bytes()
    with pytest.raises(SystemExit) as exc:
        cli.run(["status", "abc", "done", "--out", str(index.parent / "videos")])
    assert exc.value.code == 2
    with pytest.raises(library.LibraryError):
        library.set_video_status(index, "abc", "done")
    with pytest.raises(library.LibraryError, match="No existe"):
        library.set_video_status(index, "missing", "completed")
    assert index.read_bytes() == original
