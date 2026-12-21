import numpy as np
import skimage.io

from src.image_utils import load_image, remove_transparency_channel, reshape_image


def test_remove_transparency_channel_keeps_grayscale_image():
    image = np.arange(100).reshape(10, 10)

    result = remove_transparency_channel(image)

    assert result.shape == (10, 10)
    assert np.array_equal(result, image)


def test_remove_transparency_channel_keeps_rgb_image():
    image = np.zeros((10, 10, 3))

    assert remove_transparency_channel(image).shape == (10, 10, 3)


def test_remove_transparency_channel_drops_alpha_channel():
    image = np.zeros((10, 10, 4))

    assert remove_transparency_channel(image).shape == (10, 10, 3)


def test_reshape_image_scales_grayscale_image():
    image = np.zeros((10, 12))

    assert reshape_image(image, scale=0.5).shape == (5, 6)


def test_reshape_image_scales_rgb_image():
    image = np.zeros((10, 12, 3))

    assert reshape_image(image, scale=0.5).shape == (5, 6, 3)


def test_load_image_preserves_grayscale(tmp_path):
    path = tmp_path / "gray.png"
    image = (np.arange(100).reshape(10, 10) * 2).astype(np.uint8)
    skimage.io.imsave(str(path), image)

    loaded = load_image(str(path))

    assert loaded.ndim == 2
    assert loaded.shape == (10, 10)
