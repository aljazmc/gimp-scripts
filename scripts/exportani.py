from common import GIMP_VERSION, export, load_project, square

image, output = load_project("build")

square(image, 256)

# GIMP 3.2 refuses to export without hot spots, and 3.0 crashes with them
hot_spots = {}
if GIMP_VERSION >= (3, 2):
    hot_spots = {"hot_spot_x": [128], "hot_spot_y": [128]}

export("file-ani-export", image, output + ".ani",
       cursor_name="butterfly",
       author_name="gimp-scripts",
       default_delay=8,
       **hot_spots)
