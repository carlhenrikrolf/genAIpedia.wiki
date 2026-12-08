#!/usr/bin/env python3
"""Check (and optionally fix) LaTeX and Mermaid that the GitHub wiki renders badly.

Usage
    python3 tools/check_wiki_markup.py                 # check every page in the wiki
    python3 tools/check_wiki_markup.py Page-Name.md    # check given pages
    python3 tools/check_wiki_markup.py --fix [pages]   # rewrite at-risk spans in place

Exit status is 1 if problems remain (after fixing, if --fix was given), else 0.

Why this exists (behaviour verified in the wiki editor preview, December 2026)
    The wiki applies Markdown inline parsing *inside* plain $...$ and $$...$$
    before MathJax sees the formula:
      * a backslash before punctuation is dropped:  \\;=\\;  ->  ;=;   \\{x\\}  ->  {x}
      * _ or * next to punctuation becomes emphasis and splits the formula
      * a $ directly after a non-space character (– / ") is not recognised as math
      * "$$ x $$" (spaces inside the delimiters) is not recognised
    The protected forms  $`...`$  (inline) and  ```math  (display) avoid all of that.
    Independently of the delimiters:
      * \\operatorname is rejected by GitHub's macro allow-list
      * in display math, '<' followed by a letter is eaten as an HTML tag
    In Mermaid mindmaps, brackets in node text are parsed as node shapes.

--fix rewrites only spans that are at risk: inline -> $`...`$, display -> ```math,
\\operatorname{X} -> \\mathrm{X}, '<x' in display math -> '\\lt x', and ( ) in
mindmap node text -> #40; #41;. Review the diff afterwards.
"""
import argparse
import pathlib
import re
import sys

SKIP_FILES = {"AGENTS.md", "CLAUDE.md"}
BS_PUNCT = re.compile(r"\\[!\"#%&'()*+,\-./:;<=>?@\[\]^_`{|}~\\$]")
FENCE_OPEN = re.compile(r"^(\s*)```\s*([\w-]*)")
FENCE_CLOSE = re.compile(r"^\s*```\s*$")
INLINE = re.compile(r"(^|.)(?<!\\)\$(?=[^\s$])((?:\\.|[^$\\\n])*?(?:\\.|[^\s\\$]))\$(?!\d)")
SAFE_PREFIX = "([*"  # characters after which a plain $ still opens math


def inline_problems(body, prefix):
    p = []
    if "\\operatorname" in body:
        p.append("\\operatorname not allowed")
    m = BS_PUNCT.search(body)
    if m:
        p.append(f"backslash-punctuation {m.group(0)} loses its backslash")
    if "*" in body:
        p.append("* may be read as emphasis")
    if re.search(r"(?<![A-Za-z0-9\\])_", body):
        p.append("_ after punctuation may be read as emphasis")
    if not (prefix == "" or prefix.isspace() or prefix in SAFE_PREFIX):
        p.append(f"$ preceded by {prefix!r} is not recognised as math")
    return p


def display_problems(body):
    p = inline_problems(body, "")
    if body != body.strip():
        p.append("spaces just inside $$ delimiters")
    if re.search(r"<[A-Za-z]", body):
        p.append("'<' before a letter is read as an HTML tag (use \\lt)")
    return p


def mathblock_problems(body):
    p = []
    if "\\operatorname" in body:
        p.append("\\operatorname not allowed")
    if re.search(r"<[A-Za-z]", body):
        p.append("'<' before a letter is read as an HTML tag (use \\lt)")
    return p


def fix_tex(body, display):
    body = body.replace("\\operatorname{", "\\mathrm{")
    if display:
        body = re.sub(r"<(?=[A-Za-z])", r"\\lt ", body)
    return body


def mindmap_problem(line):
    """Node text containing brackets that are not a shape wrapper `id(text)`."""
    text = line.strip()
    if not re.search(r"[()\[\]{}]", text) or text.startswith("::"):
        return None
    shape = re.match(r"^([^\s()\[\]{}]+)(\(\(|\)\)|\(|\)|\[|\{\{)(.*)(\)\)|\(\(|\)|\(|\]|\}\})$", text)
    if shape:
        return None
    return "brackets in mindmap node text are parsed as a node shape (use #40; #41;)"


def process(path, fix):
    lines = path.read_text().split("\n")
    out, problems = [], []
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        m = FENCE_OPEN.match(line)
        if m:
            lang = m.group(2)
            j = i + 1
            while j < n and not FENCE_CLOSE.match(lines[j]):
                j += 1
            block = lines[i + 1:j]
            if lang == "math":
                for msg in mathblock_problems("\n".join(block)):
                    problems.append((i + 1, msg, "```math block"))
                if fix:
                    block = fix_tex("\n".join(block), True).split("\n")
            elif lang == "mermaid" and block and block[0].strip() == "mindmap":
                for k, b in enumerate(block[1:], start=i + 3):
                    msg = mindmap_problem(b)
                    if msg:
                        problems.append((k, msg, b.strip()))
                        if fix and not re.search(r"[\[\]{}]", b):
                            block[k - i - 2] = b.replace("(", "#40;").replace(")", "#41;")
            out.append(line)
            out.extend(block)
            out.extend(lines[j:j + 1])
            i = j + 1
            continue

        m1 = re.match(r"^(\s*)\$\$(.+)\$\$\s*$", line)
        m2 = re.match(r"^(\s*)\$\$\s*$", line)
        if m1 or m2:
            ind = (m1 or m2).group(1)
            if m1:
                body, j = m1.group(2), i
            else:
                j = i + 1
                while j < n and not re.match(r"^\s*\$\$\s*$", lines[j]):
                    j += 1
                body = "\n".join(x[len(ind):] if x.startswith(ind) else x for x in lines[i + 1:j])
            msgs = display_problems(body)
            for msg in msgs:
                problems.append((i + 1, msg, "$$" + body.strip()[:70] + "$$"))
            if fix and msgs:
                out.append(ind + "```math")
                out.extend(ind + b if b else b for b in fix_tex(body.strip(), True).split("\n"))
                out.append(ind + "```")
            else:
                out.extend(lines[i:j + 1])
            i = j + 1
            continue

        # inline: leave $`..`$ and code spans alone
        parts = re.split(r"(\$`[^`]*`\$|`[^`]*`)", line)
        for k in range(0, len(parts), 2):
            def rep(mm, lineno=i + 1):
                pre, body = mm.group(1), mm.group(2)
                msgs = inline_problems(body, pre)
                for msg in msgs:
                    problems.append((lineno, msg, "$" + body[:70] + "$"))
                if fix and msgs:
                    return pre + "$`" + fix_tex(body, False) + "`$"
                return mm.group(0)
            parts[k] = INLINE.sub(rep, parts[k])
        for k in range(1, len(parts), 2):  # protected spans: only macro checks apply
            if parts[k].startswith("$`") and "\\operatorname" in parts[k]:
                problems.append((i + 1, "\\operatorname not allowed", parts[k][:70]))
                if fix:
                    parts[k] = fix_tex(parts[k], False)
        out.append("".join(parts))
        i += 1

    new = "\n".join(out)
    if fix and new != "\n".join(lines):
        path.write_text(new)
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pages", nargs="*", help="Markdown files (default: all wiki pages)")
    ap.add_argument("--fix", action="store_true", help="rewrite at-risk spans in place")
    args = ap.parse_args()

    root = pathlib.Path(__file__).resolve().parent.parent
    pages = [pathlib.Path(p) for p in args.pages] or sorted(
        p for p in root.glob("*.md") if p.name not in SKIP_FILES)

    remaining = 0
    for page in pages:
        found = process(page, args.fix)
        if args.fix and found:
            print(f"fixed {page.name}: {len(found)} issue(s)")
            found = process(page, False)
        for lineno, msg, snippet in found:
            print(f"{page.name}:{lineno}: {msg}: {snippet}")
        remaining += len(found)
    if remaining:
        print(f"\n{remaining} issue(s) remaining", file=sys.stderr)
    return 1 if remaining else 0


if __name__ == "__main__":
    sys.exit(main())
