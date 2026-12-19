from pathlib import Path

import pytest

from src.youtube_study import cli, service


@pytest.mark.parametrize("prefix", [[], ["study"]])
def test_temporary_prints_summary_without_changing_saved_video(prefix, tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    saved = tmp_path / "data/videos/demo"
    saved.mkdir(parents=True)
    index = tmp_path / "data/library.json"
    index.write_text("existing index")
    (saved / "summary.md").write_text("existing summary")
    outputs = []

    def download(url, out, languages, *, force_download, quiet):
        assert languages == "es" and quiet
        outputs.append(out)
        folder = out / "demo"
        folder.mkdir(parents=True)
        (folder / "demo.es.vtt").write_text(
            "WEBVTT\n\n00:00:01.000 --> 00:00:05.000\nLas plantas necesitan agua para crecer.\n", encoding="utf-8"
        )
        return {"id": "demo", "title": "Lección temporal"}

    monkeypatch.setattr(service, "detect_source_language", lambda url: None)
    monkeypatch.setattr(service, "download_subtitles", download)
    assert cli.run([*prefix, "https://example.test/demo", "--temporary", "--lang", "es"]) == 0
    stdout = capsys.readouterr().out
    assert "Lección temporal" in stdout and "Archivos generados" not in stdout
    assert not outputs[0].parent.exists()
    assert index.read_text() == "existing index"
    assert (saved / "summary.md").read_text() == "existing summary"


@pytest.mark.parametrize("error", [OSError, KeyboardInterrupt])
def test_temporary_cleans_partial_output_on_failure(error, monkeypatch, tmp_path):
    roots = []

    def fail(url, out: Path, languages, **kwargs):
        roots.append(out.parent)
        out.mkdir(parents=True, exist_ok=True)
        (out / "partial.vtt").touch()
        raise error

    monkeypatch.setattr(cli, "process_video", fail)
    with pytest.raises(error):
        cli.run(["study", "https://example.test/demo", "--temporary", "--out", str(tmp_path / "videos")])
    assert not roots[0].exists()
    assert list(tmp_path.iterdir()) == []
