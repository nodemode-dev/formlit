"""A raw and a JPEG with the same name share one .xmp sidecar name. Saving, deleting, renaming, moving or importing one
of them keeps the other's sidecar as it was, and saving metadata into a file keeps the XMP formlit does not write."""
from pathlib import Path

import pytest

from conftest import gradient, write_jpeg

FOREIGN = (
    '<?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?>\n'
    '<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
    '<rdf:Description rdf:about="" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmlns:GCamera="http://ns.google.com/photos/1.0/camera/"'
    ' xmlns:Container="http://ns.google.com/photos/1.0/container/" xmlns:Item="http://ns.google.com/photos/1.0/container/item/"'
    ' xmp:Rating="1" GCamera:MotionPhoto="1" GCamera:MotionPhotoPresentationTimestampUs="0">'
    '<Container:Directory><rdf:Seq><rdf:li rdf:parseType="Resource"><Container:Item Item:Mime="video/mp4" Item:Semantic="MotionPhoto" Item:Length="4"/>'
    '</rdf:li></rdf:Seq></Container:Directory></rdf:Description></rdf:RDF></x:xmpmeta>\n<?xpacket end="w"?>'
)
RAW_SIDECAR = '<x:xmpmeta xmlns:x="adobe:ns:meta/"><!-- the raw file keeps its own settings here --></x:xmpmeta>'


@pytest.fixture
def pair(commands, sandbox, request):
    folder = sandbox / "pairs" / request.node.name
    folder.mkdir(parents=True)
    jpg = write_jpeg(folder / "IMG_0001.jpg", gradient())
    raw = folder / "IMG_0001.cr2"
    raw.write_bytes(b"not decoded in these tests")
    side = folder / "IMG_0001.xmp"
    side.write_text(RAW_SIDECAR, encoding="utf-8")
    res = commands("library.import", {"paths": [str(jpg)], "mode": "add", "wait": True, "skipDuplicates": False})
    assert res["ids"], res
    return {"id": int(res["ids"][0]), "jpg": jpg, "raw": raw, "side": side, "folder": folder}


def test_saving_a_jpeg_keeps_the_raw_files_sidecar(commands, pair):
    from app.services import xmpembed

    commands("photo.rate", {"ids": [pair["id"]], "rating": 4})
    res = commands("photo.saveMetadata", {"ids": [pair["id"]]})
    assert res["into"] == {"file": 1}, res
    assert pair["side"].read_text(encoding="utf-8") == RAW_SIDECAR
    assert 'xmp:Rating="4"' in (xmpembed.read(pair["jpg"]) or "")


def test_saving_a_jpeg_beside_a_raw_without_writing_into_files_is_refused(commands, pair, monkeypatch):
    from app.engine.commands import CommandError
    from app.services import xmpwrite

    monkeypatch.setitem(xmpwrite._settings, "embed", False)
    commands("photo.rate", {"ids": [pair["id"]], "rating": 2})
    with pytest.raises(CommandError):
        commands("photo.saveMetadata", {"ids": [pair["id"]]})
    assert pair["side"].read_text(encoding="utf-8") == RAW_SIDECAR


def test_deleting_a_jpeg_keeps_the_raw_files_sidecar(commands, pair, monkeypatch, tmp_path):
    from app.engine import cmd_library

    trash = tmp_path / "trash"
    trash.mkdir()
    monkeypatch.setattr(cmd_library, "_trash", lambda p: Path(p).rename(trash / Path(p).name))
    commands("photo.delete", {"ids": [pair["id"]]})
    assert not pair["jpg"].exists()
    assert pair["side"].read_text(encoding="utf-8") == RAW_SIDECAR
    assert sorted(p.name for p in trash.iterdir()) == ["IMG_0001.jpg"]


def test_renaming_a_jpeg_leaves_the_raw_files_sidecar_in_place(commands, pair):
    res = commands("photo.rename", {"ids": [pair["id"]], "template": "renamed"})
    assert [r["name"] for r in res["renamed"]] == ["renamed.jpg"], res
    assert pair["side"].read_text(encoding="utf-8") == RAW_SIDECAR
    assert not (pair["folder"] / "renamed.xmp").exists()


def test_a_jpeg_beside_a_raw_reads_its_own_metadata(pair):
    from app.services import metadata

    assert metadata.own_sidecar(pair["jpg"]) is None
    assert metadata.own_sidecar(pair["raw"]) == pair["side"]


def test_an_import_copy_never_replaces_a_sidecar_already_at_the_destination(tmp_path):
    from app.services import importer

    src, dest = tmp_path / "card", tmp_path / "library"
    src.mkdir()
    dest.mkdir()
    (src / "IMG_0002.cr2").write_bytes(b"raw")
    (src / "IMG_0002.xmp").write_text("incoming", encoding="utf-8")
    (dest / "IMG_0002.xmp").write_text("already here", encoding="utf-8")
    target = importer._destination(src / "IMG_0002.cr2", {}, dest, "", "", 1, "")
    assert target.name != "IMG_0002.cr2"
    importer._transfer(src / "IMG_0002.cr2", target, move=False)
    assert (dest / "IMG_0002.xmp").read_text(encoding="utf-8") == "already here"
    assert target.with_suffix(".xmp").read_text(encoding="utf-8") == "incoming"
    (dest / "IMG_0003.xmp").write_text("also here", encoding="utf-8")
    importer._transfer(src / "IMG_0002.cr2", dest / "IMG_0003.cr2", move=True)
    assert (dest / "IMG_0003.xmp").read_text(encoding="utf-8") == "also here"
    assert (src / "IMG_0002.xmp").read_text(encoding="utf-8") == "incoming"


def test_saving_into_a_jpeg_keeps_the_xmp_formlit_does_not_write(commands, photo):
    from app.services import metadata, xmpembed

    xmpembed.write(photo["path"], FOREIGN)
    commands("photo.rate", {"ids": [photo["id"]], "rating": 5})
    res = commands("photo.saveMetadata", {"ids": [photo["id"]]})
    assert res["into"] == {"file": 1}, res
    text = xmpembed.read(photo["path"]) or ""
    assert 'GCamera:MotionPhoto="1"' in text
    assert "Container:Directory" in text and 'Item:Semantic="MotionPhoto"' in text
    assert text.count("xmp:Rating=") == 1 and 'xmp:Rating="5"' in text
    assert metadata.parse_xmp(text)["rating"] == 5


def test_saving_a_sidecar_keeps_the_xmp_formlit_does_not_write(tmp_path):
    from app.services import metadata

    raw = tmp_path / "IMG_0004.cr2"
    raw.write_bytes(b"raw")
    raw.with_suffix(".xmp").write_text(FOREIGN, encoding="utf-8")
    metadata.write_sidecar(raw, {"rating": 3, "label": "", "meta": {}, "keywords": []}, keep_other=True)
    text = raw.with_suffix(".xmp").read_text(encoding="utf-8")
    assert 'GCamera:MotionPhoto="1"' in text and text.count("xmp:Rating=") == 1
    assert metadata.parse_xmp(text)["rating"] == 3


def test_exporting_an_original_jpeg_beside_a_raw_keeps_the_raw_files_sidecar(commands, pair, sandbox):
    from app.services import xmpembed

    out = sandbox / "out" / "pair"
    out.mkdir(parents=True)
    (out / "IMG_0001.cr2").write_bytes(b"exported raw")
    (out / "IMG_0001.xmp").write_text(RAW_SIDECAR, encoding="utf-8")
    res = commands("export.run", {"ids": [pair["id"]], "settings": {"file": {"format": "original"}, "destination": {"folder": str(out)}}, "wait": True})
    assert not res["failed"], res
    assert (out / "IMG_0001.xmp").read_text(encoding="utf-8") == RAW_SIDECAR
    assert 'crs:HasSettings="True"' in (xmpembed.read(out / "IMG_0001.jpg") or "")


def test_copying_a_jpeg_into_a_catalog_leaves_the_raw_files_sidecar_behind(pair, tmp_path):
    from app.services import catalog_io

    dst = catalog_io._copy_file(pair["jpg"], tmp_path / "copied")
    assert dst.is_file()
    assert sorted(p.name for p in dst.parent.iterdir()) == ["IMG_0001.jpg"]
    raw = catalog_io._copy_file(pair["raw"], tmp_path / "copied")
    assert raw.with_suffix(".xmp").read_text(encoding="utf-8") == RAW_SIDECAR
