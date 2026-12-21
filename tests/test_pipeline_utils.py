from pathlib import Path

from src.pipeline_utils import download_image_to_disk

CONFIG = {
    "webhost": "https://example.com/",
    "fname": "image",
    "filetype": ".png",
}


def test_download_image_to_disk_skips_existing_file(monkeypatch, tmp_path):
    monkeypatch.setattr("src.parse_utils.IMG_FOLDER", f"{tmp_path}/")
    path = Path(f"{tmp_path}/image.png")
    path.write_bytes(b"already here")

    def fail_if_called(url, filename):
        raise AssertionError("should not download when the file already exists")

    monkeypatch.setattr("src.pipeline_utils.urllib.request.urlretrieve", fail_if_called)

    assert download_image_to_disk(CONFIG) == path
    assert path.read_bytes() == b"already here"


def test_download_image_to_disk_downloads_missing_file(monkeypatch, tmp_path):
    img_folder = Path(f"{tmp_path}/nested")
    monkeypatch.setattr("src.parse_utils.IMG_FOLDER", f"{img_folder}/")

    def fake_urlretrieve(url, filename):
        assert url == "https://example.com/image"
        Path(filename).write_bytes(b"image-bytes")

    monkeypatch.setattr(
        "src.pipeline_utils.urllib.request.urlretrieve", fake_urlretrieve
    )

    path = download_image_to_disk(CONFIG)

    assert path == Path(f"{img_folder}/image.png")
    assert path.read_bytes() == b"image-bytes"
