from src.parse_utils import (
    get_image_local_fname,
    get_image_name,
    get_image_path,
    get_image_url,
    get_template_scale,
)

CONFIG = {
    "webhost": "https://example.com/",
    "fname": "image",
    "filetype": ".jpg",
    "template_scale": 0.5,
}


def test_get_image_name():
    assert get_image_name(CONFIG) == "image"


def test_get_image_url():
    assert get_image_url(CONFIG) == "https://example.com/image"


def test_get_image_local_fname_appends_filetype():
    assert get_image_local_fname(CONFIG) == "image.jpg"


def test_get_image_local_fname_keeps_existing_extension():
    config = {**CONFIG, "fname": "image.jpg"}
    assert get_image_local_fname(config) == "image.jpg"


def test_get_image_path():
    assert get_image_path(CONFIG) == "img/image.jpg"


def test_get_template_scale():
    assert get_template_scale(CONFIG) == 0.5


def test_get_template_scale_defaults_to_none():
    config = {key: value for key, value in CONFIG.items() if key != "template_scale"}
    assert get_template_scale(config) is None
