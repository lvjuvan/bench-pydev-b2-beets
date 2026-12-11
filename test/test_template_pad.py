import unittest

from beets.util import functemplate
from beets.library import DefaultTemplateFunctions

class PadFunctionTest(unittest.TestCase):
    def setUp(self):
        # Functions dict includes our new tmpl_pad
        self.funcs = DefaultTemplateFunctions().functions()

    def test_pad_left_default(self):
        tmpl = functemplate.Template("%pad{$track,3,0}")
        result = tmpl.substitute({"track": "7"}, self.funcs)
        self.assertEqual(result, "007")

    def test_pad_right(self):
        tmpl = functemplate.Template("%pad{$track,3,0,right}")
        result = tmpl.substitute({"track": "7"}, self.funcs)
        self.assertEqual(result, "700")

    def test_non_integer_width(self):
        tmpl = functemplate.Template("%pad{$track,abc,0}")
        result = tmpl.substitute({"track": "7"}, self.funcs)
        self.assertEqual(result, "7")
