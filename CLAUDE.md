# Claude instructions for this wiki

This is the [hallucipedia](https://github.com/carlhenrikrolf/hallucipedia) GitHub wiki. Style is Wikipedia-like: encyclopedic, third person, structured with headings, no first person.

## Mathematical formatting
Using latex is encouraged whenever relevant.

## Reference formatting

GitHub wikis use the Gollum renderer, which does **not** support standard Markdown footnotes (`[^1]` / `[^1]: ...`). Use HTML anchors, in the same shape as Wikipedia's cite-ref / cite-note pairs, so that each note can carry a `^` backlink to where it was cited (and `^ a b c …` when cited more than once).

### Inline citations

Each inline citation is a superscript link from a unique anchor (the `cite_ref-…`) to the matching note (the `cite_note-N`). Number footnotes in order of first appearance. Reuse the same note number when the same source is cited more than once — but give each citation site its own unique `id` so the note can backlink to all of them.

**Single-use citation** (source cited once):
```
Some claim.<sup id="cite_ref-1">[[1]](#cite_note-1)</sup>
```

**Multi-use citation** (same source cited several times) — disambiguate the citation sites with `_0`, `_1`, `_2` …:
```
First mention.<sup id="cite_ref-2_0">[[2]](#cite_note-2)</sup>
Later mention.<sup id="cite_ref-2_1">[[2]](#cite_note-2)</sup>
```

### References section

Each note is anchored with `<a name="cite_note-N"></a>` so the inline `#cite_note-N` href lands on it. The note then begins with backlink(s) to the citation site(s).

**Single-use note** — one `^` linking back to the single citation site:
```
## References

<a name="cite_note-1"></a>**1.** [^](#cite_ref-1) Author, A. (Year). Title. *Journal*, vol(issue), pages.
```

**Multi-use note** — a literal `^` followed by lettered backlinks (`a`, `b`, `c`, …), one per citation site, in the order they were used:
```
<a name="cite_note-2"></a>**2.** ^ [a](#cite_ref-2_0) [b](#cite_ref-2_1) Author, A. (Year). Title. *Journal*, vol(issue), pages.
```

The bare `^` in the multi-use form is not itself a link (matching Wikipedia's rendering); only the letters are clickable.
