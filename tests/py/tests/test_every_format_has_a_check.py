"""Every format of project.sh, and xcf, has a check in export_checks.py, so
a new format can't go untested.

Needs gimp-console-3.0 on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_every_format_has_a_check.py
"""
import unittest

import gimp
from export_checks import Checks, formats


@unittest.skipIf(gimp.skip_reason() or not gimp.pillow(),
                 gimp.skip_reason() or "needs Pillow")
class EveryFormatHasACheckTest(unittest.TestCase):

    def test_every_format_has_a_check(self):
        missing = [f for f in formats() if not hasattr(Checks, "check_" + f)]
        self.assertEqual(missing, [], "formats without a check in export_checks.py")
