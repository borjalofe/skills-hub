# ATS Checklist

Run this pass before any wording proposal. Parsing failures make every other improvement invisible. Report each item as PASS, RISK, or FAIL with the location in the document.

## 1. File and text layer

- PDF has a real text layer. Copy-paste from the PDF produces readable sentences, not glyph soup.
- No scanned image as the only content. If it is a scan, stop and ask for a text PDF or Markdown.
- Fonts are embedded. Special characters (accented letters, currency, arrows) survive copy-paste.
- File name is professional: `name-surname-cv.pdf`, not `CV_final_v7(2).pdf`.

## 2. Structure

- Standard section headings, recognizable in English or in the CV language: Summary, Experience, Education, Skills, Languages, Certifications, Projects.
- Single column. No text boxes, no sidebars, no icons carrying meaning, no tables holding experience content.
- No critical content in page headers, footers, or image overlays.
- Reading order after copy-paste matches the visual order. Two-column layouts commonly invert it.
- Contact block: name, role, email, phone, location, one link each. No contact info in a graphic.

## 3. Dates and chronology

- One date format for the whole document. `Jan 2022 - Mar 2024`, not a mix of `01/2022`, `Jan 2022`, and `2022`.
- Every role has start and end. `Present` is acceptable for the current role.
- Reverse chronological, unless the document deliberately leads with a summary.
- No unexplained gaps over six months. If one exists, ask the candidate whether there is a story worth one line; never invent one.
- Overlapping roles are explained or removed. Overlap without explanation reads as an error.

## 4. Titles and employers

- Title line and dates on the same line or adjacent lines, so a parser binds them together.
- Employer name spelled as the market spells it.
- No seniority inflation that the duties cannot defend. No deflation either: a role doing delivery work labeled "intern" is parsing-safe but seniority-hostile.
- Location format consistent: `City, Country` or `Remote`. One convention, whole document.

## 5. Keywords, honestly

- Terms come from real work described in the document. This is coverage, not stuffing.
- Use both forms where recruiters search both: acronym and expansion (`CI/CD` and `continuous integration`), singular and plural, framework and language.
- Each keyword appears in a context that shows use. A skills list of forty terms with no bullet proving any of them is a red flag for a human reader.
- Do not mirror the job description. Unless the user asked for job alignment, this pass is about the candidate's own true surface.
- Remove skill claims that no bullet, project, or role supports. Flag them `UNSUPPORTED`; do not silently delete when the candidate may still have the skill.

## 6. Bullet formatting

- Standard bullet glyphs only. Emoji, arrows, and icon fonts break in plain-text pipelines.
- One idea per bullet. Two clauses joined by "and" usually hide two weaker claims.
- Verb first, past tense for past roles, present tense for the current role, consistent across the document.
- Bullet length: one to three lines. Anything longer stops being scannable.
- No first person pronouns in bullets. No passive constructions that hide the actor.

## 7. Length and density

- One page under five years, two pages after, three only for a deep specialist or staff track with real content.
- Whitespace used to group, not to pad. A half-empty second page is a defect.
- No paragraph blocks in experience sections. Prose belongs in the summary only.

## 8. Parse smoke test

Run these checks and report the result explicitly:

1. Copy the PDF content into a plain text buffer, and state what order sections appear in.
2. Confirm headings are literal text, not styled images.
3. Confirm each experience entry parses as: title, employer, dates, bullets.
4. Confirm no field depends on a table cell boundary to be understood.

## 9. What an ATS cannot fix

Say this plainly when it applies: a parse-perfect document with activity-only bullets still fails the human stage. ATS work raises the floor, not the ceiling.

## Reporting format for this pass

| Check | Status | Location | Fix |
| --- | --- | --- | --- |
| Two-column layout inverts date order | RISK | Experience, page 2 | Flatten to single column |

Order findings by severity: parse blockers first, seniority undercutting second, cosmetic last.
