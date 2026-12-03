"""Every export script writes a valid file of its format, checked by what is
inside it (see export_checks.py). All the export scripts run in one GIMP
session on a temporary copy of scripts/, as project.sh runs them, so
nothing is written into the repository. They take about a minute a
project.

Needs gimp-console-3.0 on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_exports_are_valid.py
"""
import shutil
import tempfile
import unittest
from pathlib import Path

import gimp
from export_checks import PROBE, SIZES, Checks, formats, output


@unittest.skipIf(gimp.skip_reason() or not gimp.pillow(),
                 gimp.skip_reason() or "needs Pillow")
class ExportsAreValidTest(unittest.TestCase):

    def test_exports_are_valid(self):
        checks = Checks(self)
        for project in gimp.each_project(self):
            with tempfile.TemporaryDirectory() as tmp:
                scripts = Path(tmp, "scripts")
                shutil.copytree(gimp.SCRIPTS, scripts, ignore=shutil.ignore_patterns("__pycache__"))
                probed = Path(tmp, "probe")
                probed.mkdir()
                result = None
                with self.subTest(project=project):
                    result = gimp.probe(project, PROBE, tmp=probed, scripts=scripts)
                if result is None:
                    continue
                full = None
                for format in formats():
                    with self.subTest(project=project, format=format):
                        if format in gimp.MISSING:
                            self.skipTest("GIMP_MISSING: this GIMP was built without it")
                        self.assertNotIn(format, result["errors"], result["errors"].get(format))
                        path = output(tmp, project, format)
                        self.assertTrue(path.is_file(), f"no {path.name}")
                        self.assertGreater(path.stat().st_size, 0, f"{path.name} is empty")
                        if full is None:
                            from PIL import Image
                            with Image.open(output(tmp, project, "png")) as png:
                                full = png.size
                        getattr(checks, "check_" + format)(path, SIZES.get(format, full),
                                                           result["layers"])
