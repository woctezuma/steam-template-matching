from src.data_utils import load_config_for_template_image, load_config_for_test_images
from src.match_utils import run_template_matching_using_configs
from src.pipeline_utils import download_image_to_disk


def main():
    template_config = load_config_for_template_image()
    test_configs = load_config_for_test_images()

    for config in [template_config, *test_configs]:
        download_image_to_disk(config, verbose=True)

    for test_config in test_configs:
        run_template_matching_using_configs(
            test_config=test_config,
            template_config=template_config,
            show_images=True,
            verbose=True,
        )

    return


if __name__ == "__main__":
    main()
