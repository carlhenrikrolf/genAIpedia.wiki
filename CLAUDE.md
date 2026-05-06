# Claude instructions for this wiki

This is the [hallucipedia](https://github.com/carlhenrikrolf/hallucipedia) GitHub wiki. Pages cover topics in neuroscience, philosophy of mind, and adjacent areas. Style is Wikipedia-like: encyclopedic, third person, structured with headings, no first person.

## Reference formatting

GitHub wikis use the Gollum renderer, which does **not** support standard Markdown footnotes (`[^1]` / `[^1]: ...`). Use HTML anchors instead.

**Inline citation** — superscript link to the note:
```
Some claim.<sup>[[1]](#fn1)</sup>
```

**Notes section** — anchor target before each entry:
```
## Notes

<a name="fn1">**1.**</a> Author, A. (Year). Title. *Journal*, vol(issue), pages.

<a name="fn2">**2.**</a> ...
```

The `<a name="fnn">` tag creates the anchor that the `#fnn` href jumps to. Number footnotes in order of first appearance. Reuse the same number if a source is cited more than once.
