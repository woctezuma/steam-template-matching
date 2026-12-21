import urllib.request
from pathlib import Path

from src.image_utils import load_image, reshape_image
from src.parse_utils import get_image_path, get_image_url


def download_image_to_disk(config, verbose=False):
    path = Path(get_image_path(config))
    if path.exists():
        return path
    if verbose:
        print(f"Downloading {get_image_url(config)} to {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(get_image_url(config), path)
    return path


def download_image(config, scale=1.0, allow_transparency=False):
    image = load_image(
        path_or_url=get_image_url(config),
        allow_transparency=allow_transparency,
    )
    return reshape_image(image, scale=scale)


def load_image_from_disk(config, scale=1.0, allow_transparency=False):
    image = load_image(
        path_or_url=get_image_path(config),
        allow_transparency=allow_transparency,
    )
    return reshape_image(image, scale=scale)
