import textwrap

import pytest

from check_comments import ROOT, check_paths, check_python, check_script, in_scope, tracked_files


def python_lines(source):
    return [violation.line for violation in check_python("sample.py", textwrap.dedent(source))]


def script_lines(source):
    return [violation.line for violation in check_script("sample.tsx", textwrap.dedent(source))]


def test_repository_has_no_disallowed_comments():
    violations = check_paths(tracked_files(ROOT))
    assert violations == [], "\n".join(str(violation) for violation in violations)


@pytest.mark.parametrize(
    "relative, expected",
    [
        ("organize_plan.py", True),
        ("tests/test_settings.py", True),
        ("web/app/page.tsx", True),
        ("web/lib/utils.ts", True),
        ("check_comments.py", True),
        (".claude/skills/tool/script.py", False),
        (".agents/skills/tool/index.ts", False),
        ("phoebe.config.ts", False),
        ("web/tailwind.config.js", False),
        ("web/next-env.d.ts", False),
        ("web/node_modules/pkg/index.js", False),
        ("tools/mediainfo/helper.py", False),
        ("README.md", False),
        ("run-tests.yml", False),
    ],
)
def test_scope(relative, expected):
    assert in_scope(relative) is expected


@pytest.mark.parametrize(
    "source",
    [
        "#!/usr/bin/env python3\nvalue = 1\n",
        "# -*- coding: utf-8 -*-\nvalue = 1\n",
        "#!/usr/bin/env python3\n# coding: utf-8\nvalue = 1\n",
        "# /// script\n# requires-python = '>=3.9'\n# dependencies = []\n# ///\nvalue = 1\n",
        "# Copyright 2026 Mike Allison\n# All rights reserved.\nvalue = 1\n",
        "# SPDX-License-Identifier: MIT\nvalue = 1\n",
        "# Licensed under the MIT License\nvalue = 1\n",
        "# This file is under the Apache 2.0 license.\nvalue = 1\n",
        "# Archimedius media organizer\n# Copyright 2026 Mike Allison\nvalue = 1\n",
        "import os  # noqa: F401\n",
        "import os  # noqa: F401, E402\n",
        "# ruff: noqa: E501\nvalue = 1\n",
        "value = thing.attr  # type: ignore[attr-defined]\n",
        "value = thing.attr  # pyright: ignore[reportAttributeAccessIssue]\n",
        "# mypy: ignore-errors\nvalue = 1\n",
        "if value:  # pragma: no cover\n    pass\n",
        "# fmt: off\nvalue = [1,2]\n# fmt: on\n",
        "value = [1,2]  # fmt: skip\n",
        "value = thing.attr  # type: ignore[attr-defined]  # noqa: E501\n",
        "# See https://docs.python.org/3/library/tokenize.html\nvalue = 1\n",
        "# Tk on macOS needs this ordering,\n# https://bugs.python.org/issue12345\nvalue = 1\n",
        'text = "# not a comment"\n',
        '"""Module docstring."""\n',
        'def public():\n    """Public function docstring."""\n',
        'class Public:\n    """Public class docstring."""\n\n'
        '    def method(self):\n        """Public method docstring."""\n',
        'class Public:\n    class Inner:\n        """Public nested class."""\n',
        'if True:\n    def conditional():\n        """Still module level."""\n',
        'async def fetch():\n    """Public coroutine docstring."""\n',
    ],
)
def test_python_keeps(source):
    assert python_lines(source) == []


@pytest.mark.parametrize(
    "source, lines",
    [
        ("# Create the main frame\nvalue = 1\n", [1]),
        ("value = 1  # set value\n", [1]),
        ("# TODO: fix this later\nvalue = 1\n", [1]),
        ("# TODO: check license terms\nvalue = 1\n", [1]),
        ("# value = 2\nvalue = 1\n", [1]),
        ("# --- section -----------------\nvalue = 1\n", [1]),
        ("import os  # noqa\n", [1]),
        ("import os  # noqa: F401 unused on purpose\n", [1]),
        ("value = thing.attr  # type: ignore\n", [1]),
        ("value = thing.attr  # pyright: ignore\n", [1]),
        ("value = 1\n#!/usr/bin/env python3\n", [2]),
        ("value = 1\n# Copyright 2026 Mike Allison\n", [2]),
        ("# Narration about https\nvalue = 1\n", [1]),
        ('def _private():\n    """Private docstring."""\n', [2]),
        ('class Public:\n    def __init__(self):\n        """Dunder docstring."""\n', [3]),
        ('class Public:\n    def _helper(self):\n        """Private method."""\n', [3]),
        ('class _Private:\n    def method(self):\n        """Method of private class."""\n', [3]),
        ('class _Private:\n    """Private class."""\n', [2]),
        ('def outer():\n    def inner():\n        """Nested function."""\n', [3]),
        ('def outer():\n    class Inner:\n        """Nested class."""\n', [3]),
        ("def public():\n    # explain the next step\n    return 1\n", [2]),
    ],
)
def test_python_kills(source, lines):
    assert python_lines(source) == lines


def test_python_kills_docstrings_on_private_class_and_its_methods():
    source = 'class _Private:\n    """Private class."""\n\n    def method(self):\n        """Method."""\n'
    assert python_lines(source) == [2, 5]


@pytest.mark.parametrize(
    "source",
    [
        "// Copyright 2026 Mike Allison\n// Licensed under MIT\nexport const a = 1;\n",
        "/* SPDX-License-Identifier: MIT */\nexport const a = 1;\n",
        "// eslint-disable-next-line no-console\nconsole.log(1);\n",
        "/* eslint-disable react/no-danger, no-console */\nconst a = 1;\n",
        "// oxlint-disable-next-line no-unused-vars\nconst a = 1;\n",
        "// @ts-expect-error the upstream type omits this field\nconst a = b.c;\n",
        "// prettier-ignore\nconst matrix = [1,0,0,1];\n",
        '/// <reference types="next" />\nexport const a = 1;\n',
        "const mod = await import(/* @vite-ignore */ path);\n",
        "const value = /*#__PURE__*/ make();\n",
        "const value = /* @__PURE__ */ make();\n",
        "/* istanbul ignore next */\nconst a = 1;\n",
        "/* c8 ignore next 2 */\nconst a = 1;\n",
        "/** @jsxImportSource @emotion/react */\nconst a = 1;\n",
        "/** Joins class names. */\nexport function cn() {}\n",
        "/** The default page. */\nexport default function Page() {}\n",
        "/**\n * Button props.\n */\nexport interface ButtonProps {\n  /** The size. */\n  size: string;\n}\n",
        "export class Store {\n  /** Reads a value. */\n  read() {}\n}\n",
        "export class Store {\n  /** Reads a value. */\n  public read() {}\n}\n",
        "export class Store {\n  /** Shared. */\n  static read() {}\n}\n",
        "/** Reads a value. */\nfunction read() {}\nexport { read };\n",
        "/** Reads a value. */\nconst read = () => 1;\nexport { other, read as load };\n",
        "/** Options. */\ninterface Options {}\nexport type { Options };\n",
        "/** The page. */\nfunction Page() {}\nexport default Page;\n",
        "export type Options = {\n  /** Whether it is on. */\n  enabled: boolean;\n};\n",
        "// Next needs this, see https://nextjs.org/docs/app\nconst a = 1;\n",
        'const url = "https://example.com//path";\n',
        "const text = 'a // b /* c */';\n",
        "const t = `a // ${value} /* b */ ${`nested // ${x}`}`;\n",
        "const re = /\\/\\//g;\nconst other = /[/]*/;\n",
        "const half = total / 2 / 3;\n",
        "if (ready) /[/*]/.test(value);\n",
        "while (next()) /[/*]/.exec(value);\n",
        "const mean = (a + b) / 2 / count;\n",
        "const x = f(a) / g(b);\n",
        'export const Link = () => <a href="https://x.dev">Visit https://x.dev</a>;\n',
        "export const Tag = () => <div>one</div>;\nconst n = 4 / 2;\n",
        "export const Close = () => <input value={x} />;\n",
    ],
)
def test_script_keeps(source):
    assert script_lines(source) == []


@pytest.mark.parametrize(
    "source, lines",
    [
        ("// Create the header\nconst a = 1;\n", [1]),
        ("const a = 1; // trailing narration\n", [1]),
        ("/* block narration */\nconst a = 1;\n", [1]),
        ("export const Page = () => (\n  <div>\n    {/* Header */}\n  </div>\n);\n", [3]),
        ("// @ts-ignore\nconst a = b.c;\n", [1]),
        ("// @ts-expect-error\nconst a = b.c;\n", [1]),
        ("// eslint-disable-next-line\nconsole.log(1);\n", [1]),
        ("// TODO: tidy up\nconst a = 1;\n", [1]),
        ("// TODO: check license terms\nconst a = 1;\n", [1]),
        ("export class Store {\n  /** Internal. */\n  private read() {}\n}\n", [2]),
        ("export class Store {\n  /** Internal. */\n  protected read() {}\n}\n", [2]),
        ("export class Store {\n  /** Internal. */\n  #count = 0;\n}\n", [2]),
        ("/** Reads. */\nfunction read() {}\nexport { other };\n", [1]),
        ('/** Reads. */\nfunction read() {}\nexport { read } from "./x";\n', [1]),
        ("/** Reads. */\nfunction read() {}\n// export { read };\n", [1, 3]),
        ("if (ready) /[/*]/.test(value); // after a control regex\n", [1]),
        ("// const old = 1;\nconst a = 1;\n", [1]),
        ("/** Not exported. */\nfunction helper() {}\n", [1]),
        ("class Local {\n  /** Member of a private class. */\n  read() {}\n}\n", [2]),
        ("export function run() {\n  /** Inside a function body. */\n  const a = 1;\n}\n", [2]),
        ("const a = 1;\n// Copyright 2026 Mike Allison\n", [2]),
        ("// first line\n// second line\nconst a = 1;\n", [1, 2]),
        ("const s = 'it\\'s';\n// after a string\n", [2]),
        ("const t = `x ${y}`;\n// after a template\n", [2]),
        ("const r = /ab/;\n// after a regex\n", [2]),
        ("export const Tag = () => <div>one</div>; // after jsx\n", [1]),
    ],
)
def test_script_kills(source, lines):
    assert script_lines(source) == lines
