import numpy as np

from src.match_utils import (
    compute_correlation_image,
    compute_score,
    show_template_matching_result,
)


def test_compute_correlation_image_finds_exact_match():
    rng = np.random.default_rng(42)
    image = rng.random((20, 20))
    template = image[5:10, 7:12].copy()

    result = compute_correlation_image(image, template)

    assert result.shape == (16, 16)
    assert np.isclose(np.max(result), 1.0)


def test_show_template_matching_result_with_grayscale_images(monkeypatch):
    monkeypatch.setattr("src.match_utils.plt.show", lambda: None)
    rng = np.random.default_rng(42)
    image = rng.random((20, 20))
    template = image[5:10, 7:12].copy()
    result = compute_correlation_image(image, template)
    score = compute_score(result)

    show_template_matching_result(result, image, template, score)


def test_compute_score_returns_max():
    result = np.array([[0.1, 0.9], [0.4, 0.2]])
    assert np.isclose(compute_score(result), 0.9)


def test_compute_score_verbose(capsys):
    result = np.array([[0.567]])
    score = compute_score(result, verbose=True)
    assert np.isclose(score, 0.567)
    assert "Correlation score: 0.57" in capsys.readouterr().out


def test_compute_score_verbose_formats_two_decimals(capsys):
    result = np.array([[0.9999]])
    compute_score(result, verbose=True)
    assert "Correlation score: 1.00" in capsys.readouterr().out


def test_compute_score_verbose_pads_trailing_zero(capsys):
    result = np.array([[0.9]])
    compute_score(result, verbose=True)
    assert "Correlation score: 0.90" in capsys.readouterr().out


def test_compute_correlation_image_preserves_singleton_spatial_axis():
    rng = np.random.default_rng(42)
    image = rng.random((20, 20))
    template = image[:, 7:12].copy()

    result = compute_correlation_image(image, template)

    assert result.shape == (1, 16)


def test_compute_correlation_image_squeezes_channel_axis():
    rng = np.random.default_rng(42)
    image = rng.random((20, 20, 3))
    template = image[5:10, 7:12].copy()

    result = compute_correlation_image(image, template)

    assert result.shape == (16, 16)
    assert np.isclose(np.max(result), 1.0)
