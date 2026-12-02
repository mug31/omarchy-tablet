"""Checks for bin/tabletlib.py. Run: python3 -m unittest discover tests"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bin"))
import tabletlib  # noqa: E402

HOSTILE = [
    'X" }) hl.exec_cmd("touch /tmp/pwn") --',
    'back\\slash" quote',
    "line\nbreak\"",
    "plain name",
]


def unquote(literal):
    """Read one Lua string literal from `literal`, the way Lua's lexer would."""
    assert literal[0] == '"'
    out, i = [], 1
    while True:
        c = literal[i]
        if c == "\\":
            nxt = literal[i + 1]
            out.append({"n": "\n", "\\": "\\", '"': '"'}[nxt])
            i += 2
        elif c == '"':
            return "".join(out), i + 1
        else:
            out.append(c)
            i += 1


class LuaStr(unittest.TestCase):
    def test_roundtrip(self):
        for name in HOSTILE:
            value, end = unquote(tabletlib.lua_str(name))
            self.assertEqual(value, name)
            self.assertEqual(end, len(tabletlib.lua_str(name)), "trailing code after the literal")

    def test_hostile_name_stays_inside_the_literal(self):
        lua = "hl.device({ name = %s })" % tabletlib.lua_str(HOSTILE[0])
        _, end = unquote(lua[lua.index('"', lua.index("name")):])
        self.assertTrue(lua[lua.index('"', lua.index("name")):][end:].strip().startswith("})"))


if __name__ == "__main__":
    unittest.main()
