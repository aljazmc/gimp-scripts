"""A universal test, for every project."""


def test_image(image, project_dir):
    """A Full HD image of named layers, each covering the whole canvas."""
    assert (image.get_width(), image.get_height()) == (1920, 1080)
    layers = image.get_layers()
    assert layers, "no layer"
    for layer in layers:
        assert layer.get_name(), "a layer without a name"
        assert (layer.get_width(), layer.get_height()) == (1920, 1080), \
            layer.get_name()
