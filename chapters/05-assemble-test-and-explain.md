# 5. Assemble, test and explain a command

A command is usable when a reader can run it in their own directory, predict where it will look for input, and understand how to respond to a failure. Make those behaviors part of the interface.

## Separate the three jobs

1. `price_cents(hours)` implements the price policy without opening files.
2. `read_report(stream)` validates the CSV, applies the policy and returns accepted records and diagnostics.
3. `main()` owns argument parsing, the file path, printing and the exit status.

Read the [example directions](../examples/README.md), then run the report from the book root:

```sh
python3 examples/booking-report.py examples/bookings.csv
python3 examples/test-booking-report.py -v
```

A relative input path is interpreted against the current working directory, not the directory where the script lives. The test suite runs the command in a temporary different directory with a relative path to prove this. If you invoke the program elsewhere, pass the actual path to the script and a path to the CSV from that working directory.

## Decide what success means

The report prints accepted ID, quoted-as-needed tab-delimited room, and integer cents to standard output, followed by a human-readable total line. This is a terminal report, not a single machine-readable TSV document: the final total line has a different format. Recoverable row diagnostics go to standard error and do not make the entire command fail. Missing/unreadable files, invalid UTF-8, an incorrect header or a structural CSV error caught by the reader stop the command with exit status 2. Do not infer “all input valid” from exit status 0. Inspect diagnostics and decide separately whether they must block a real downstream use.

This small report holds accepted rows, IDs and messages in memory, then prints only after a successful parse. That keeps the output free of partial reports after a fatal parse error, with memory that grows with the number of stored records and diagnostics. For much larger input, a two-pass or staged-output design could bound memory but introduces extra I/O and requires care if the input changes. Do not optimize away a predictable interface for a small report.

## Demonstrate the work

Complete the [assessment](../practice/worksheet.md) with a trace, one failing test from a deliberate mutation, and an explanation of why the corrected report is justified. Then try the new booking file without consulting the old totals. Passing code is evidence for the cases it actually tested; explain one case you would add before handing the report to someone else.

## Before moving on

1. Which function owns file opening, and why is it useful to keep it out of pricing?
2. Why do recoverable row errors and a fatal parse error have different exit statuses here?
3. If another program must consume the result, what would you change in the output contract?

Check: main, so price can be checked in isolation; continuing is deliberate only for readable records; make a documented single structure (for example one JSON report with rows, total and a diagnostics field).
