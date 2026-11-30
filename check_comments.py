import ast
import io
import re
import subprocess
import sys
import tokenize
from pathlib import Path
from typing import Iterable, List, NamedTuple, Optional, Sequence, Set, Tuple

ROOT = Path(__file__).resolve().parent

PYTHON_SUFFIXES = (".py",)
SCRIPT_SUFFIXES = (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".mts", ".cts")
EXCLUDED_PREFIXES = (".agents/", ".claude/", ".phoebe/", "tools/")
EXCLUDED_PARTS = ("node_modules", ".next", "dist", "build", "venv")

NON_CODE_TOKENS = (
    tokenize.COMMENT,
    tokenize.NL,
    tokenize.NEWLINE,
    tokenize.ENCODING,
    tokenize.ENDMARKER,
)

LINK = re.compile(r"https?://")
LICENSE = re.compile(
    r"\bcopyright\b|\u00a9|\bSPDX-License-Identifier:|\blicensed under\b"
    r"|\bunder the [\w .-]+ licen[cs]e\b|\bpermission is hereby granted\b",
    re.IGNORECASE,
)

PYTHON_DIRECTIVES = [
    re.compile(pattern)
    for pattern in (
        r"noqa:\s*[A-Z]+[0-9]+(\s*,\s*[A-Z]+[0-9]+)*",
        r"ruff:\s*noqa:\s*[A-Z]+[0-9]+(\s*,\s*[A-Z]+[0-9]+)*",
        r"type:\s*ignore\[[\w-]+(\s*,\s*[\w-]+)*\]",
        r"pyright:\s*ignore\[\w+(\s*,\s*\w+)*\]",
        r"mypy:.+",
        r"pragma:\s*no cover",
        r"fmt:\s*(off|on|skip)",
    )
]

SCRIPT_DIRECTIVES = [
    re.compile(pattern)
    for pattern in (
        r"(eslint|oxlint)-disable(-next-line|-line)?\s+[@\w/-]+(\s*,\s*[@\w/-]+)*(\s+--\s.*)?",
        r"(eslint|oxlint)-enable(\s+[@\w/-]+(\s*,\s*[@\w/-]+)*)?",
        r"@ts-expect-error\s+\S.*",
        r"prettier-ignore",
        r"@vite-ignore",
        r"[@#]__PURE__",
        r"(v8|c8|istanbul)\s+ignore\b.*",
        r"@jsxImportSource\s+\S+",
    )
]

REFERENCE_DIRECTIVE = re.compile(r"///\s*<reference\s.*/>")
DECORATORS = r"\s*(@\w+(\([^)]*\))?\s*)*"
INLINE_EXPORT = re.compile(DECORATORS + r"export\b")
NON_PUBLIC_MEMBER = re.compile(DECORATORS + r"((private|protected)\b|#)")
DECLARATION = re.compile(
    DECORATORS + r"(declare\s+)?(abstract\s+)?(async\s+)?"
    r"(function\s*\*?|class|interface|type|enum|const|let|var)\s+([\w$]+)"
)
EXPORT_LIST = re.compile(r"\bexport\s+(type\s+)?\{([^}]*)\}(?!\s*from\b)")
EXPORT_DEFAULT_NAME = re.compile(r"\bexport\s+default\s+([\w$]+)\s*(;|$)", re.MULTILINE)
EXPORTED_CONTAINER = re.compile(
    r"\bexport\s+(default\s+)?((abstract|declare)\s+)*(class|interface|type|enum)\b"
)


class Violation(NamedTuple):
    path: str
    line: int
    message: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: {self.message}"


class ScriptComment(NamedTuple):
    line: int
    end_line: int
    text: str
    block: bool
    own_line: bool
    leading: bool
    in_exported_container: bool
    next_code: str


def tracked_files(root: Path) -> List[Path]:
    output = subprocess.run(
        ["git", "ls-files", "-z"], cwd=root, check=True, capture_output=True, text=True
    ).stdout
    return [root / name for name in output.split("\0") if name and in_scope(name)]


def in_scope(relative: str) -> bool:
    name = relative.replace("\\", "/")
    if not name.endswith(PYTHON_SUFFIXES + SCRIPT_SUFFIXES):
        return False
    if name.startswith(EXCLUDED_PREFIXES) or name.endswith(".d.ts"):
        return False
    parts = name.split("/")
    if any(part in EXCLUDED_PARTS for part in parts[:-1]):
        return False
    return ".config." not in parts[-1]


def is_python_directive(body: str) -> bool:
    segments = [segment.strip() for segment in re.split(r"\s+#", body)]
    return all(
        any(pattern.fullmatch(segment) for pattern in PYTHON_DIRECTIVES) for segment in segments
    )


def python_comment_violations(path: str, source: str) -> List[Violation]:
    tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    lines = source.splitlines()
    comments: List[Tuple[int, int, str, bool]] = []
    for token in tokens:
        if token.type == tokenize.COMMENT:
            row, col = token.start
            own_line = lines[row - 1][:col].strip() == ""
            comments.append((row, col, token.string, own_line))

    first_code_line = next(
        (token.start[0] for token in tokens if token.type not in NON_CODE_TOKENS),
        len(lines) + 1,
    )

    allowed = set()
    header = [row for row, _, _, own in comments if own and row < first_code_line]
    if any(LICENSE.search(text) for row, _, text, _ in comments if row in header):
        allowed.update(header)

    for row, _, text, _ in comments:
        if row == 1 and text.startswith("#!"):
            allowed.add(row)
        if row <= 2 and re.match(r"#.*?coding[:=]\s*[-\w.]+", text):
            allowed.add(row)

    in_script_block = False
    for row, _, text, own in comments:
        stripped = text.rstrip()
        if own and stripped == "# /// script":
            in_script_block = True
        if in_script_block:
            allowed.add(row)
            if stripped == "# ///":
                in_script_block = False

    texts = {row: text for row, _, text, _ in comments}
    for block in group_blocks([(row, col, own) for row, col, _, own in comments]):
        if any(LINK.search(texts[row]) for row in block):
            allowed.update(block)

    violations = []
    for row, _, text, _ in comments:
        if row in allowed or is_python_directive(text[1:]):
            continue
        violations.append(Violation(path, row, f"comment: {text.strip()[:60]}"))
    return violations


def group_blocks(comments: Sequence[Tuple[int, int, bool]]) -> List[List[int]]:
    blocks: List[List[int]] = []
    previous: Optional[Tuple[int, int, bool]] = None
    for row, col, own in comments:
        if previous and own and previous[2] and row == previous[0] + 1 and col == previous[1]:
            blocks[-1].append(row)
        else:
            blocks.append([row])
        previous = (row, col, own)
    return blocks


def docstring_node(node: ast.AST) -> Optional[ast.Expr]:
    body = getattr(node, "body", None)
    if not body or not isinstance(body[0], ast.Expr):
        return None
    value = body[0].value
    if isinstance(value, ast.Constant) and isinstance(value.value, str):
        return body[0]
    return None


def python_docstring_violations(path: str, source: str) -> List[Violation]:
    tree = ast.parse(source)
    violations: List[Violation] = []

    def visit(node: ast.AST, public_scope: bool) -> None:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                public = public_scope and not child.name.startswith("_")
                docstring = docstring_node(child)
                if docstring is not None and not public:
                    violations.append(
                        Violation(path, docstring.lineno, f"docstring on non-public {child.name}")
                    )
                visit(child, public and isinstance(child, ast.ClassDef))
            else:
                visit(child, public_scope)

    visit(tree, True)
    return violations


def check_python(path: str, source: str) -> List[Violation]:
    try:
        tree_violations = python_docstring_violations(path, source)
    except SyntaxError as error:
        return [Violation(path, error.lineno or 1, f"cannot parse: {error.msg}")]
    return sorted(python_comment_violations(path, source) + tree_violations)


REGEX_PRECEDERS = set("(,=:[!&|?{};+-*%<>~^")
CONTROL_KEYWORDS = {"if", "while", "for", "with"}
REGEX_KEYWORDS = {
    "return",
    "typeof",
    "instanceof",
    "in",
    "of",
    "new",
    "delete",
    "void",
    "throw",
    "case",
    "do",
    "else",
    "yield",
    "await",
}


def script_comments(source: str) -> List[ScriptComment]:
    comments: List[ScriptComment] = []
    pending: List[Tuple[int, int, str, bool, bool, bool]] = []
    braces: List[bool] = []
    parens: List[bool] = []
    templates: List[int] = []
    statement = ""
    last_significant = ""
    last_word = ""
    line = 1
    line_has_code = False
    seen_code = False
    index = 0
    length = len(source)

    def flush(next_code: str) -> None:
        for start_line, end_line, text, own_line, leading, container in pending:
            block = text.startswith("/*")
            comments.append(
                ScriptComment(
                    start_line, end_line, text, block, own_line, leading, container, next_code
                )
            )
        pending.clear()

    def skip_string(start: int, quote: str) -> int:
        position = start + 1
        while position < length:
            char = source[position]
            if char == "\\":
                position += 2
                continue
            if char == quote:
                return position + 1
            if char == "\n":
                return position
            position += 1
        return position

    while index < length:
        char = source[index]
        pair = source[index : index + 2]
        if char == "\n":
            line += 1
            line_has_code = False
            statement += " "
            index += 1
            continue
        if char in " \t\r":
            statement += " "
            index += 1
            continue
        if pair == "//" and not (
            index > 0 and source[index - 1] == ":" and source[index - 2 : index - 1].isalpha()
        ):
            end = source.find("\n", index)
            end = length if end == -1 else end
            container = bool(braces) and braces[-1]
            pending.append(
                (line, line, source[index:end], not line_has_code, not seen_code, container)
            )
            index = end
            continue
        if pair == "/*":
            end = source.find("*/", index + 2)
            end = length if end == -1 else end + 2
            text = source[index:end]
            container = bool(braces) and braces[-1]
            end_line = line + text.count("\n")
            pending.append((line, end_line, text, not line_has_code, not seen_code, container))
            line += text.count("\n")
            index = end
            continue

        if pending:
            flush(source[index : index + 200])
        line_has_code = True
        seen_code = True

        if char in "'\"":
            index = skip_string(index, char)
            last_significant = "a"
            statement += " "
            continue
        if char == "`" or (char == "}" and templates and templates[-1] == len(braces)):
            if char == "}":
                templates.pop()
            position = index + 1
            while position < length:
                current = source[position]
                if current == "\\":
                    position += 2
                    continue
                if current == "\n":
                    line += 1
                if current == "`":
                    position += 1
                    break
                if source[position : position + 2] == "${":
                    templates.append(len(braces))
                    position += 2
                    break
                position += 1
            index = position
            last_significant = "a"
            statement += " "
            continue
        if char == "/" and (
            (
                last_significant in REGEX_PRECEDERS
                or last_significant == ""
                or last_word in REGEX_KEYWORDS
            )
            and not (index > 0 and source[index - 1] == "<")
            and source[index + 1 : index + 2] != ">"
        ):
            position = index + 1
            in_class = False
            while position < length and source[position] != "\n":
                current = source[position]
                if current == "\\":
                    position += 2
                    continue
                if current == "[":
                    in_class = True
                elif current == "]":
                    in_class = False
                elif current == "/" and not in_class:
                    position += 1
                    break
                position += 1
            index = position
            last_significant = "a"
            continue
        if char == "{":
            braces.append(bool(EXPORTED_CONTAINER.search(statement)))
            statement = ""
        elif char == "}":
            if braces:
                braces.pop()
            statement = ""
        elif char == ";":
            statement = ""
        else:
            statement += char
        if char == "(":
            parens.append(last_word in CONTROL_KEYWORDS)
        elif char == ")" and parens and parens.pop():
            last_word = ""
            last_significant = ";"
            index += 1
            continue
        if char.isalnum() or char in "_$":
            word_end = index
            while word_end < length and (source[word_end].isalnum() or source[word_end] in "_$"):
                word_end += 1
            last_word = source[index:word_end]
            statement += source[index + 1 : word_end]
            index = word_end
            last_significant = "a"
            continue
        last_word = ""
        last_significant = char
        index += 1

    flush("")
    return comments


def exported_names(source: str, comments: Sequence[ScriptComment]) -> Set[str]:
    code = source
    for comment in comments:
        code = code.replace(comment.text, " ", 1)
    names = {match.group(1) for match in EXPORT_DEFAULT_NAME.finditer(code)}
    for match in EXPORT_LIST.finditer(code):
        for item in match.group(2).split(","):
            words = item.split()
            if words and words[0] == "type":
                words = words[1:]
            if words:
                names.add(words[0])
    return names


def script_comment_allowed(
    comment: ScriptComment, license_header: bool, exported: Set[str]
) -> bool:
    text = comment.text
    if comment.leading and license_header:
        return True
    if REFERENCE_DIRECTIVE.fullmatch(text.strip()):
        return True
    body = text[2:-2] if comment.block else text[2:]
    body = body.strip().lstrip("*").strip()
    if any(pattern.fullmatch(body) for pattern in SCRIPT_DIRECTIVES):
        return True
    if not (text.startswith("/**") and comment.block):
        return False
    if INLINE_EXPORT.match(comment.next_code):
        return True
    declaration = DECLARATION.match(comment.next_code)
    if declaration and declaration.group(7) in exported:
        return True
    return comment.in_exported_container and not NON_PUBLIC_MEMBER.match(comment.next_code)


def check_script(path: str, source: str) -> List[Violation]:
    comments = script_comments(source)
    license_header = any(LICENSE.search(comment.text) for comment in comments if comment.leading)
    exported = exported_names(source, comments)

    blocks: List[List[ScriptComment]] = []
    for comment in comments:
        previous = blocks[-1][-1] if blocks else None
        if (
            previous
            and not comment.block
            and not previous.block
            and comment.own_line
            and previous.own_line
            and comment.line == previous.end_line + 1
        ):
            blocks[-1].append(comment)
        else:
            blocks.append([comment])

    violations = []
    for block in blocks:
        linked = any(LINK.search(comment.text) for comment in block)
        for comment in block:
            if linked or script_comment_allowed(comment, license_header, exported):
                continue
            first = comment.text.strip().splitlines()[0][:60]
            violations.append(Violation(path, comment.line, f"comment: {first}"))
    return violations


def check_file(path: Path, root: Path = ROOT) -> List[Violation]:
    try:
        name = path.resolve().relative_to(root).as_posix()
    except ValueError:
        name = str(path)
    source = path.read_text(encoding="utf-8")
    if path.suffix in PYTHON_SUFFIXES:
        return check_python(name, source)
    return check_script(name, source)


def check_paths(paths: Iterable[Path], root: Path = ROOT) -> List[Violation]:
    violations: List[Violation] = []
    for path in paths:
        violations.extend(check_file(path, root))
    return violations


def main(argv: Sequence[str]) -> int:
    paths = [Path(arg) for arg in argv] if argv else tracked_files(ROOT)
    violations = check_paths(paths)
    for violation in violations:
        print(violation)
    if violations:
        print(
            f"{len(violations)} comment(s) not allowed. See the No comments rule in AGENTS.md.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
