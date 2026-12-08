**Agent instructions for this wiki.**
These instructions apply to any AI coding agent working on this wiki. Tool-specific entry points (e.g. `CLAUDE.md` for Claude Code) are thin shims that import this file, so a single edit here propagates to every agent that respects an `AGENTS.md`-style convention.

This is [genAIpedia](https://github.com/carlhenrikrolf/genAIpedia/wiki) GitHub wiki. Style is Wikipedia-like: encyclopedic, third person, structured with headings, no first person.

## More on Style

I often want to answer questions relating to hypotheses about the world. This means that I may prime AIs with my thoughts and conceptualisations on various topics. This does not mean that I want articles to repeat my hypotheses. I want original sources framed in their own words (encyclopedia-like) but highlighted such that my questions and concerns are clearly addressed.

## Filenames

The filename determines the title of your wiki page, and the file extension determines how your wiki content is rendered. 


Wikis use [GitHub's open-source Markup library](https://github.com/github/markup) to convert the markup, and it determines which converter to use by a file's extension. For example, if you name a file foo.md or foo.markdown, wiki will use the Markdown converter, while a file named foo.textile will use the Textile converter.

Don't use the following characters in your wiki page's titles: \ / : * ? " < > |. Users on certain operating systems won't be able to work with filenames containing these characters. Be sure to write your content using a markup language that matches the extension, or your content won't render properly.

## Headers

Note that no `#...`/`<h1>...</h1>` title is needed! A header will automatically be added according to the name of the file (with the `.md` extension removed and `-`s replaced by spaces). For subsections please use `##` and for subsubsections `###`.

## Tables and Figures

Using tables is encouraged when appropriate.

Making diagrams in [Mermaid](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) is encouraged when appropriate. Useful kinds of diagrams include, but are not limited to: [flowcharts](https://mermaid.ai/open-source/syntax/flowchart.html), [state diagrams](https://mermaid.ai/open-source/syntax/stateDiagram.html), [pie charts](https://mermaid.ai/open-source/syntax/pie.html), [quadrant charts](https://mermaid.ai/open-source/syntax/quadrantChart.html) (scatter plot), [mindmaps](https://mermaid.ai/open-source/syntax/mindmap.html) (tree), [timelines](https://mermaid.ai/open-source/syntax/timeline.html), [xy charts](https://mermaid.ai/open-source/syntax/xyChart.html) (line plots), [radar](https://mermaid.ai/open-source/syntax/radar.html) (spiderweb), [treemaps](https://mermaid.ai/open-source/syntax/treemap.html) ("square pie"), [Venn diagrams](https://mermaid.ai/open-source/syntax/venn.html), and [treeview](https://mermaid.ai/open-source/syntax/treeView.html) (cladogram).

A Mermaid syntax error does not fail quietly: the whole diagram is replaced by an "Unable to render rich display" box. Common pitfalls:

- **Mindmaps:** brackets in node text define the node's shape, so `P(True) on own answers` is a parse error and `Control (M1 vs M2)` silently becomes a rounded node reading "M1 vs M2". Write literal parentheses as Mermaid entity codes: `P#40;True#41; on own answers`. Use brackets only for intended shapes, e.g. `root((Topic))`.
- **Flowcharts:** put labels containing brackets, quotes or other punctuation in double quotes: `A["f(x) = 0"] --> B`.
- **Timelines:** `:` separates events, so a colon inside an event's text starts a new event.

## Mathematics

You can assume a deep knowledge of applied mathematics (but not necessarily of pure). Using LaTeX is encouraged whenever relevant (see [LaTeX syntax on this wiki](#latex-syntax-on-this-wiki) below for how to write it so that it renders). It is good practice to relate mathematics to examples. Motivational examples relate the formalism to real-world natural processes and engineering problems. Explaining a differential equation through chemical dynamics is a motivational example. Illustrative examples sacrifice realism for clarity and use analogies to explain concepts. Explaining epistemic logic through the muddy children problem is an illustrative example.

### LaTeX syntax on this wiki

The wiki applies Markdown formatting *inside* plain `$...$` and `$$...$$` before the formula is typeset. A backslash before punctuation is silently dropped (`\;=\;` renders as `;=;`, `\{x\}` as `{x}`, `\|x\|` as `|x|`), and `_` or `*` next to punctuation is read as italics, which splits the formula and leaves raw LaTeX on the page. GitHub's two protected forms avoid this:

- **Display math:** always use a fenced `math` block, never `$$...$$`:
  ````
  ```math
  M_t = \lambda\sum_{j \lt t}(1-\lambda)^{\,t-1-j} A_j
  ```
  ````
- **Inline math:** plain `$...$` is fine for simple formulas made only of letters, digits, `^`, operators such as `+ - = ( )`, and commands such as `\alpha` or `\mathbb{R}`. Use `` $`...`$ `` (dollar–backtick) instead whenever the formula contains any of:
  - a backslash followed by punctuation: `\,` `\;` `\!` `\{` `\}` `\|` `\\` `\$`;
  - `_` right after a non-letter (`}_`, `)_`, `\|_`), as in `\mathbb{Q}_{>0}` or `\|x\|_2`;
  - any `*`, as in `f^*` or `f^{**}`.

  Also use `` $`...`$ `` when the opening `$` directly follows a non-space character such as `–`, `/` or `"` (for example `` $1$–$`3^\circ`$ `` or `` $\psi$/$`W`$ ``); a plain `$` there is not recognised as math. When in doubt, use `` $`...`$ ``: it always works.
- **No `\operatorname`:** it is rejected by GitHub's macro allow-list and shows a red error. Write `\mathrm{sgn}`, `\mathrm{diag}`, `\mathrm{softmax}_j` instead.
- **`<` in display math:** write `\lt` (and `\gt`); `j<t` is read as an HTML tag even inside a `math` block.
- **No spaces just inside the delimiters:** `$x$`, not `$ x $`.
- **Literal dollar signs** in prose (prices) are fine as long as they are not paired with another `$` on the same line in a way that looks like a formula; inside math write `\$` within `` $`...`$ ``, e.g. `` $`+\$5.00`$ ``.

## Hyperlinks

Hyperlinks within genAIpedia are encouraged. Use GitHub's native wiki-link (Gollum) syntax for internal links: `[[Aztec Philosophy]]` links to the `Aztec-Philosophy.md` page (GitHub treats spaces and hyphens as equivalent when resolving the target). When the link text should differ from the page name, put the display text first and the page name after a pipe: `[[Nezahualcoyotl|Aztec-Philosophy]]`.

Do **not** write internal links as `[Aztec Philosophy](Aztec-Philosophy.md)` or as a full URL like `[Aztec Philosophy](https://github.com/carlhenrikrolf/genAIpedia/wiki/Aztec-Philosophy.md)`. Any link whose target ends in `.md`—relative *or* absolute—is 302-redirected by GitHub to the raw Markdown file (`raw.githubusercontent.com/...`) instead of the compiled wiki page, which is not desired. The `[[...]]` form renders to the compiled page, never hardcodes the repository name (so it survives repo renames), and automatically becomes a "create this page" link when the target does not yet exist.

Hyperlinks to other online encyclopedias such as Wikipedia, Encyclopedia Britannica, Scholarpedia, and the Stanford Encyclopedia of Philosophy are also encouraged. In this case, write the name of the encyclopedia in parenthesis and hyperlink that. For example, `Nezahualcoyotl ([Wikipedia](https://en.wikipedia.org/wiki/Nezahualcoyotl_(tlatoani)))`. Online textbooks such as the Feynman Lectures or euphonics.org may also be linked in this way. In exceptional cases a blog post may also be linked in this way, but then it should be well-written, explaining the concept well, and include citations to what it is explaining. Scientific articles should use the referencing format instead.

## Reference formatting

GitHub wikis use the Gollum renderer, which does **not** support standard Markdown footnotes (`[^1]` / `[^1]: ...`). Use HTML anchors arranged like Wikipedia's `cite_ref-…` / `cite_note-…` pair, so each note can carry a `^` backlink to where it was cited (and `^ a b c …` when cited more than once).

The GitHub wiki sanitizer silently rewrites `id="…"` on most tags to `id="user-content-…"` while leaving `href="#…"` unchanged, which breaks fragment links — so a Wikipedia-style `<sup id="cite_ref-1">` does **not** work. Use `<a name="…">` instead; that attribute is preserved as-is. A single `<a>` element may carry both `name` (the anchor target a backlink lands on) and `href` (the forward link to the note), and the templates below rely on this dual role.

### Inline citations

Number footnotes in order of first appearance. Reuse the same note number when the same source is cited more than once, but give every citation site its own unique anchor `name` so the note can backlink to each one separately.

**Single-use citation** (source cited once):
```
Some claim.<sup><a name="cite_ref-1" href="#cite_note-1">[1]</a></sup>
```

**Multi-use citation** (same source cited several times) — disambiguate the citation sites with `_0`, `_1`, `_2` …:
```
First mention.<sup><a name="cite_ref-2_0" href="#cite_note-2">[2]</a></sup>
Later mention.<sup><a name="cite_ref-2_1" href="#cite_note-2">[2]</a></sup>
```

### References section

The references list is a Markdown ordered list — the numbering comes from the renderer's `<ol>`, matching Wikipedia's `<ol class="references">`. Each item opens with the `cite_note-N` anchor and either a clickable `^` backlink (single-use) or a non-clickable `^` followed by lettered superscript backlinks (multi-use).

**Single-use note** — one clickable `^` jumping back to the single citation site:
```
## References

1. <a name="cite_note-1" href="#cite_ref-1">^</a> Author, A. (Year). Title. *Journal*, vol(issue), pages.
```

**Multi-use note** — a non-clickable `^`, then lettered backlinks (`a`, `b`, `c`, …) in the order the citation sites appear in the article, rendered as superscript italics:
```
2. <a name="cite_note-2">^</a> <sup>*[a](#cite_ref-2_0)* *[b](#cite_ref-2_1)*</sup> Author, A. (Year). Title. *Journal*, vol(issue), pages.
```

The bare `^` in the multi-use form is plain text (matching Wikipedia, where only the letters are clickable in a multi-use note); the anchor that catches inline `#cite_note-N` href clicks is the `<a name="cite_note-N">` wrapping that `^`.

## Checking markup before publishing

The script [`tools/check_wiki_markup.py`](https://raw.githubusercontent.com/wiki/carlhenrikrolf/genAIpedia/tools/check_wiki_markup.py) flags LaTeX and Mermaid that the wiki will render incorrectly, following the rules above. Agents that can run Python should run it on every page they create or edit, and must still follow the rules above when they cannot (for example in a chat app with no code execution):

```
python3 tools/check_wiki_markup.py Page-Name.md         # report problems (exit status 1 if any)
python3 tools/check_wiki_markup.py --fix Page-Name.md   # rewrite the affected formulas in place
python3 tools/check_wiki_markup.py                      # check every page
```

`--fix` converts at-risk inline math to `` $`...`$ ``, at-risk display math to a `math` block, `\operatorname` to `\mathrm`, `<` in display math to `\lt`, and parentheses in mindmap nodes to `#40;`/`#41;`. Review the diff afterwards. After pushing, open the page and confirm there are no red math error boxes, no raw `$...$` in the text, and no "Unable to render rich display" boxes.

## Git Commands
After editing an entry, the agent should commit and push. If an error of any sort occurs, the human should be notified before doing anything though. Commits should be descriptive and end with a `Co-authored-by:` trailer attributing the agent that produced the edit (e.g., `Co-authored-by: Claude <noreply@anthropic.com>` or `Co-authored-by: Gemini <gemini-code-assist@google.com>`). This is of course not necessary if an agent is in a situation where it cannot access git or the repository.