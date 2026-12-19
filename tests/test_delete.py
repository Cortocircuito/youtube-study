import json
from pathlib import Path

import pytest

from src.youtube_study import cli, library


@pytest.fixture
def videos(tmp_path: Path) -> Path:
    root = tmp_path / "videos"
    entries = []
    for key in ("abc", "other"):
        folder = root / key
        folder.mkdir(parents=True)
        (folder / "summary.md").write_text("ejemplo")
        entries.append({"id": key, "path": f"videos/{key}", "title": key.upper(), "extra": 42})
    (tmp_path / "library.json").write_text(json.dumps({"videos": entries}))
    return root


def test_delete_requires_confirmation_and_preserves_other_entries(videos, capsys):
    path = videos.parent / "library.json"
    original = path.read_bytes()
    args = ["delete", "abc", "--out", str(videos)]
    assert cli.run(args) == 0
    preview = capsys.readouterr().out
    assert "ABC" in preview and "--yes" in preview and str(videos / "abc") in preview
    assert path.read_bytes() == original and (videos / "abc/summary.md").exists()
    assert cli.run([*args, "--yes"]) == 0
    assert not (videos / "abc").exists()
    assert (videos / "other/summary.md").exists()
    assert json.loads(path.read_text())["videos"] == json.loads(original)["videos"][1:]


@pytest.mark.parametrize("case", ["missing", "invalid", "duplicate", "symlink", "wrong_path", "traversal"])
def test_delete_rejects_unsafe_requests(videos, case):
    path = videos.parent / "library.json"
    entries = json.loads(path.read_text())["videos"]
    key = "abc"
    if case == "missing":
        entries.pop(0)
    elif case == "invalid":
        entries.append({})
    elif case == "duplicate":
        entries.append(entries[0])
    elif case == "symlink":
        (videos / "abc").rename(videos / "saved")
        (videos / "abc").symlink_to(videos / "other", target_is_directory=True)
    elif case == "wrong_path":
        entries[0]["path"] = "videos/other"
    else:
        key = "../videos/abc"
        entries[0]["id"] = key
    path.write_text(json.dumps({"videos": entries}))
    original = path.read_bytes()
    with pytest.raises(library.LibraryError):
        cli.run(["delete", key, "--out", str(videos), "--yes"])
    assert path.read_bytes() == original
    assert all((videos / name / "summary.md").exists() for name in ("abc", "other"))


def test_delete_can_retry_after_index_write_failure(videos, monkeypatch):
    args = ["delete", "abc", "--out", str(videos), "--yes"]
    with monkeypatch.context() as patch:

        def fail(*args):
            raise library.LibraryError("sin espacio")

        patch.setattr(library, "save_library", fail)
        with pytest.raises(library.LibraryError, match="repite"):
            cli.run(args)
    assert not (videos / "abc").exists()
    assert cli.run(args) == 0
    assert library.get_video(videos.parent / "library.json", "abc") is None
