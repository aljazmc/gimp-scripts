import gi

gi.require_version("Gimp", "3.0")
gi.require_version("Gegl", "0.4")

from gi.repository import Gegl, Gimp

WIDTH = 1920
HEIGHT = 1080
CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2
RADIUS = 300


def add_layer(image, name):
    layer = Gimp.Layer.new(image, name, WIDTH, HEIGHT,
                           Gimp.ImageType.RGBA_IMAGE, 100.0,
                           Gimp.LayerMode.NORMAL)
    image.insert_layer(layer, None, 0)
    return layer


def add_sky(image):
    sky = add_layer(image, "Sky")
    Gimp.context_set_foreground(Gegl.Color.new("#14213d"))
    Gimp.context_set_background(Gegl.Color.new("#3a6ea5"))
    Gimp.context_set_gradient_fg_bg_rgb()
    sky.edit_gradient_fill(Gimp.GradientType.LINEAR, 0.0, False, 1, 0.0, True,
                           0, 0, 0, HEIGHT)


def add_circle(image):
    circle = add_layer(image, "Circle")
    image.select_ellipse(Gimp.ChannelOps.REPLACE, CENTER_X - RADIUS,
                         CENTER_Y - RADIUS, 2 * RADIUS, 2 * RADIUS)
    Gimp.context_set_foreground(Gegl.Color.new("#fca311"))
    circle.edit_fill(Gimp.FillType.FOREGROUND)
    Gimp.Selection.none(image)


def template():
    image = Gimp.Image.new(WIDTH, HEIGHT, Gimp.ImageBaseType.RGB)
    Gimp.context_set_antialias(True)
    Gimp.context_set_feather(False)
    add_sky(image)
    add_circle(image)
    return image
