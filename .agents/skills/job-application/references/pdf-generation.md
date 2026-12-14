# PDF Generation

Optional, and only after the drafts exist. The default run writes nothing at all.

## Consent and location

1. Drafts are delivered in chat first. Only then ask: "Generate the PDFs? If so, where?"
2. Path: use the one the user names. If they say yes without a path, propose one and wait, for example `./output/<company>-<role>/`.
3. Never write into the directory that holds the user's original CV unless they point there explicitly.
4. Never touch, move, or overwrite the original CV or LinkedIn export. They are inputs, not outputs.

## Renderer

Check what exists before promising a file: `pandoc` with `wkhtmltopdf`, `weasyprint`, or headless `chromium`. Pick the first pipeline already installed.

If none is available, say so plainly and offer Markdown or a single HTML file instead. Do not install packages, do not download binaries, and do not report a PDF that does not exist.

## Finals

Write exactly two files unless the user asked for more:

```
<Name>-<Role>-CV.pdf
<Name>-<Role>-Cover.pdf
```

Sanitize the name to ASCII letters, digits, and hyphens: transliterate accents (`Núñez` to `Nunez`), and if transliteration would empty the name, keep the role alone. No spaces in the filename, no company branding, no date suffix that will confuse the next application.

## Verify before claiming success

For each final:

- the file exists and is larger than a few KB;
- it opens as a PDF, checked by header bytes;
- it has a text layer, checked with `pdftotext <file> -`, which must return the candidate's name and the first heading; when no text extractor exists, use `pdfinfo` or `strings` and report `text layer: not verified` instead of claiming it;
- the page count is sane: two pages for a CV, one for the letter. Outside that band is a reported warning, never a silent fix, and a longer CV stands when the user asked for one.

A PDF that renders with no readable text is an ATS failure: report it as failed and fix the pipeline. A final that fails verification is never deleted to hide the failure; it stays where it is and the report says `failed verification`.

## Delete intermediates

Every file this run created for rendering goes, immediately after the finals verify:

- temporary HTML or LaTeX sources;
- Markdown copies made only to feed the renderer;
- generated stylesheets, template partials, image conversions;
- any scratch directory this run created.

Delete only paths this run created. Never delete a file the user owned before the run, and never delete the finals.

When a step fails halfway, clean up the artifacts this run produced instead of leaving a half-built tree, and report what was removed.

## Report

Close with a short block:

```
Written:
  <absolute path>/CV.pdf (2 pages, 84 KB, text layer OK)
  <absolute path>/Cover.pdf (1 page, 31 KB, text layer OK)
Deleted intermediates: cv.tmp.html, cover.tmp.md, render/
Originals untouched: <original CV filename>
```

If the user asked to keep a source, keep exactly that one and name it under `Kept by request`.
