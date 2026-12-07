# Whole-document review under Dr. Cole’s nine questions

Use the current proposal owner and its compiled source list, not an archived draft.
This packet contains a read-only reusable candidate search:

```bash
python3 audit_prose.py /verified/proposal/root --output /new/review/PATTERN_CANDIDATES.json
```

The output directory must already exist. The command follows active `\input`
statements from `main.tex`, excludes commented inputs and bibliography/preamble
files, records prose-source hashes and Git revision, and flags contextual candidates.
It never edits source, builds or runs a solver, reads images, assigns a quality
score or declares a phrase wrong. Inline comments are omitted from candidate text;
quoted terms, stable labels and equations can still match. Read full paragraphs
and adjacent equations before making a change. Manually review unflagged text for
argument, duplication and missing choices; these cannot be established by regex.

## Initial diagnostic snapshot

`PATTERN_CANDIDATES.json` records 7 active prose sources and 158 category/line
candidates at the pinned proposal revision. One source line can appear under
several questions, so this is not a count of writing defects or unresolved comments.
The full request inventory, not this candidate count, defines feedback coverage.

| Review question | Candidate lines | Required contextual check |
|---|---|---|
| Am I starting in the wrong place or interrupting the argument? | 3 | Engineering objective precedes apparatus; definitions support nearby study. |
| Am I making a simple action sound complicated? | 5 | Actor/action/object and purpose are explicit. |
| Am I using awkward or imprecise technical terminology? | 61 | Terminology agrees with equation and actual input/prediction roles. |
| Do headings or claims read like taglines? | 52 | Heading names content; claim identifies an operation or decision. |
| Am I repeating statements or saying something that adds little? | 5 | Sentence adds information beyond preceding paragraph/caption. |
| Am I promising to make technical decisions later? | 9 | Research choice is named, justified and concrete; missing choice becomes a task. |
| Does phrasing change or obscure technical meaning? | 8 | Compared quantities, weighting, resistance path and physical units are correct. |
| Am I carrying internal project or code language into the report? | 6 | Implementation language is translated when it affects reader understanding. |
| Am I naming collaborators or internal tools instead of explaining work? | 9 | Credit is retained, while methods explain protocol/data/calculation/use first. |

## Disposition procedure

For each candidate, record file/line, full before-text in owner support, question,
linked C-request IDs, reason and after-location. Use dispositions **revised**,
**retained with reason**, **already addressed with evidence**, or **research/source
choice unresolved**. Check headings, table cells and captions as well as body prose.
A word can remain correctly in a cited title, historical description or defined
implementation variable; preserve source titles, keys, stable labels and math.

Examples in the current draft:

- The energy explanation says every right-hand term is heat rate. Its fluid
  balance has advected enthalpy. Repair the units claim and terminology while
  preserving the balance, then check whether nearby prose makes the same error.
- The methods already distinguish apparent developing pressure and wall shear
  in places. Review every pressure-demand usage by its physical definition;
  replacing all occurrences with pressure loss would introduce errors.
- The future-campaign paragraph already says records will arrive as tests occur.
  Preserve that qualification while switching emphasis from a person’s plan to
  protocol, comparable conditions and measurements. Do not call records available.
- Baseline/exterior/internal alternatives already have clear parameter definitions,
  but their numeric bounds remain deferred. A smoother sentence cannot complete
  that request; W03–W06 must produce a justified first-study specification.

After structural revision, regenerate candidates in a new review bundle and
compare dispositions, not hit totals. Recheck actual source meaning and full
feedback coverage before build/publication. The frozen initial snapshot is not
updated in place to make progress look better.

## Implemented revision

See the [nine-question full-source review](NINE_QUESTION_REVIEW.md), [all 55 dispositions](IMPLEMENTATION.md) and separate final candidate snapshot. The initial snapshot above stays unchanged as intake evidence. Candidate counts are not writing-quality scores.
