import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import importlib.util as _ilu, pathlib as _pl, sys as _sys
def _load_sibling(_name, _file):
    _spec = _ilu.spec_from_file_location(_name, _pl.Path(__file__).resolve().parent / _file)
    _mod = _ilu.module_from_spec(_spec); _sys.modules[_name] = _mod; _spec.loader.exec_module(_mod); return _mod
bpt = _load_sibling("build_perm_tree", "saqr-build_perm_tree.py")


class TestBuildPermTree(unittest.TestCase):
    def test_find_auth_file_picks_largest_matching_bundle(self):
        with tempfile.TemporaryDirectory() as d:
            small = os.path.join(d, "a_small.js")
            large = os.path.join(d, "b_large.js")
            tail = os.path.join(d, "z_tail.js")
            with open(small, "w", encoding="utf-8") as f:
                f.write("userRouteAuth={MONITOR:{url:'/m'}};" + "x" * 50)
            with open(large, "w", encoding="utf-8") as f:
                f.write("userRouteAuth={MONITOR:{url:'/m'}};" + "x" * 500)
            with open(tail, "w", encoding="utf-8") as f:
                f.write("userRouteAuth={MONITOR:{url:'/m'}};" + "x" * 100)
            self.assertEqual(bpt.find_auth_file(d), large)

    def test_fallback_parser_extracts_non_monitor_user_route_auth(self):
        src = (
            'var x=1;'
            't.userRouteAuth={DASHBOARD:{url:"/dash",control:[EDIT]},'
            'SETTINGS:{url:"/settings?label=}ignored{",control:[ADMIN]}};'
            'var y=2;'
        )
        obj_src, entries = bpt.parse_user_route_auth(src, {})
        self.assertIsNotNone(obj_src)
        self.assertIn("DASHBOARD", entries)
        self.assertIn("SETTINGS", entries)
        self.assertEqual(entries["DASHBOARD"]["url"], "/dash")
        self.assertEqual(entries["SETTINGS"]["url"], "/settings?label=}ignored{")

    def test_fallback_parser_rejects_unbalanced_object(self):
        src = 'userRouteAuth={DASHBOARD:{url:"/dash"'
        obj_src, entries = bpt.parse_user_route_auth(src, {})
        self.assertIsNone(obj_src)
        self.assertEqual(entries, {})


    def test_monitor_balanced_braces_and_single_quoted_urls(self):
        src = (
            't.userRouteAuth={MONITOR:{url:"/m?q=}},"},'
            "DASHBOARD:{url:'/dash?a=1,b=2',control:[EDIT]}};"
        )
        obj_src, entries = bpt.parse_user_route_auth(src, {})
        self.assertIsNotNone(obj_src)
        self.assertEqual(entries["MONITOR"]["url"], "/m?q=}},")
        self.assertEqual(entries["DASHBOARD"]["url"], "/dash?a=1,b=2")


if __name__ == "__main__":
    unittest.main()
