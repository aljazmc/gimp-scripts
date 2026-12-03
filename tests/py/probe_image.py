"""What the test_* files about the image check: every project painted in
GIMP and inspected inside it before it is flattened (see gimp.py), once
per test run."""


PROBE = '''
image = build(flatten=False)


def walk(items):
    for item in items:
        yield item
        if item.is_group():
            yield from walk(item.get_children())


layers = []
for layer in walk(image.get_layers()):
    _, x, y = layer.get_offsets()
    alpha = None
    if not layer.is_group() and layer.has_alpha():
        histogram = layer.histogram(Gimp.HistogramChannel.ALPHA, 0.0, 1.0)
        alpha = histogram[1]  # mean alpha, 0..255
    value = None
    if not layer.is_group():
        histogram = layer.histogram(Gimp.HistogramChannel.VALUE, 0.0, 1.0)
        value = histogram[2]  # standard deviation of the value
    layers.append({
        "name": layer.get_name(),
        "group": layer.is_group(),
        "visible": layer.get_visible(),
        "opacity": layer.get_opacity(),
        "bounds": [x, y, layer.get_width(), layer.get_height()],
        "alpha": alpha,
        "value_std": value,
    })

emit({
    "size": [image.get_width(), image.get_height()],
    "base": image.get_base_type().value_nick,
    "precision": image.get_precision().value_nick,
    "layers": layers,
})
'''
