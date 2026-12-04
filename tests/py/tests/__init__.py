"""The Python tests, one test a file. unittest discover finds them here, as a
package, and puts tests/py first on sys.path, so they import the helpers
there: gimp, export_checks, load_common, name_taken, probe_image,
probe_render.

Run all: python3 -m unittest discover tests/py
Run one: python3 -m unittest discover tests/py -p test_layers_are_visible.py
"""
