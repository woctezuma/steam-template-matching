from pathlib import Path

import mediapy as media
import skimage.io
import skimage.transform

NUM_RGB_CHANNELS = 3


def remove_transparency_channel(image):
    if image.ndim == 3 and image.shape[2] > NUM_RGB_CHANNELS:
        return image[..., :NUM_RGB_CHANNELS]
    return image


def reshape_image(image, scale=1.0):
    factors = (scale, scale) + (1,) * (image.ndim - 2)
    return skimage.transform.rescale(image, factors)


def load_image(path_or_url, allow_transparency=False):
    if Path(path_or_url).exists():
        image = skimage.io.imread(path_or_url)
    else:
        image = media.read_image(path_or_url)
    if not allow_transparency:
        image = remove_transparency_channel(image)
    return image
