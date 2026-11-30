# Python Programming (AI Plus One)

## About the book

Build a Python command that turns a messy booking export into a report you can explain and test. This compact rough first draft is for new programmers who know basic arithmetic and can organize files, including first-time college programmers and adults returning to coding. It starts with one price decision and ends with validation, debugging and a repeatable command. No coding-agent experience is needed. This is the five-chapter introductory reading copy, not a reprint of the broader source book.

## Start reading

Open [Trace expressions and decisions](chapters/01-trace-expressions-and-decisions.md), browse the [complete chapter index](chapters/README.md), or run the [booking report](examples/README.md). This repository is the Markdown reading edition.

## Chapter guide

**Part I. Make one decision reliable**

1. [Trace expressions and decisions](chapters/01-trace-expressions-and-decisions.md): turn the words “at least” into a boundary test.
2. [Define a function with a contract](chapters/02-functions-with-contracts.md): write a price function with a stated input, result and failure.

**Part II. Deal with real-shaped input**

3. [Organize collections and read CSV files](chapters/03-collections-and-csv.md): handle quoted commas, incomplete rows, and repeated IDs.
4. [Debug from observable behavior](chapters/04-debug-from-observable-behavior.md): locate a wrong subtotal and make the bug fail a test.
5. [Assemble, test and explain a command](chapters/05-assemble-test-and-explain.md): reproduce a result and its diagnostics from a different working directory.

## How to teach or study it

Begin with a computation that students can do without a computer. Keep its result as a check when the code starts reading files. The [proposed teaching notes](teaching/README.md) sequence independent tracing, testing a function, and interpreting file and command failures. The [assessment](practice/worksheet.md) asks learners to show a test before and after a repair and defend their decisions on a fresh fixture. A peer can provide the same review prompt as an AI tool.

## What's in this repo

| Resource | Link | Coverage | Status |
|---|---|---|---|
| Chapters | [Chapter index](chapters/README.md) | Five written chapters | Rough first draft |
| Exercises | [Chapters](chapters/README.md) | Three checks per chapter, 15 total | Rough first draft |
| Assessment and key | [Worksheet](practice/worksheet.md) and [scoring key](practice/answer-key.md) | One main task and one unseen transfer | Proposed, not classroom-tested |
| Teaching notes | [Proposed sequence](teaching/README.md) | Five chapters and the final task | Rough draft |
| Figure | [Validation order](figures/README.md) | One SVG with description | Visually checked |
| Code and data | [Examples](examples/README.md) | One CLI, one synthetic CSV fixture, one test suite | Tested with Python 3.12 |
| Slides, videos, standalone quizzes | None | None in this reading edition | Not found |
| EPUB, PDF, live site, or LMS exports | None | No exports checked into this edition | Not found |

## Credits, license, and corrections

Prepared for Nicholas Brown's AI Plus One series. The chapters, booking scenario, code and figure are original to this compact draft. No reuse license is supplied here. Use the [issue tracker](https://github.com/nikbearbrown/python-programming-ai-one/issues) to report a problem; include the chapter or command, an input you can share, and the expected and observed results.
