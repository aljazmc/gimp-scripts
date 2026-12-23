"""The tests of cyberpunk-butterfly00."""

from gi.repository import Gimp

LAYERS = ["Body", "Body glow", "Wings", "Wings glow", "Grid", "Grid glow",
          "Sun", "Sun glow", "Sky"]


def test_layers(image, project_dir):
    """Sky at the bottom, the butterfly's body on top, and each of the sun,
    the grid, the wings and the body with a glow added under it."""
    layers = image.get_layers()
    assert [layer.get_name() for layer in layers] == LAYERS
    for layer in layers:
        glow = layer.get_name().endswith(" glow")
        additive = layer.get_mode() == Gimp.LayerMode.ADDITION
        assert glow == additive, layer.get_name()
