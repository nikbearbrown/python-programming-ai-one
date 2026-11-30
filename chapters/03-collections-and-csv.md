# 3. Organize collections and read CSV files

The second person at the desk sends a spreadsheet export. Some records have a missing field and the name “Ceramics, East” contains a comma. A report must read the CSV structure before it decides whether a row describes a valid booking. Splitting each line at commas confuses separators with quoted text.

## Think in terms of records

A list is an ordered collection. The CSV reader yields a list of text fields for each logical record. Open the file in text mode with an explicit encoding and with `newline=""`, as recommended by Python's [CSV documentation](https://docs.python.org/3/library/csv.html). Let the CSV reader interpret quoted fields and embedded line breaks.

```python
import csv
from io import StringIO

source = StringIO('B01,"Ceramics, East",2\n')
fields = next(csv.reader(source))
print(fields)  # ['B01', 'Ceramics, East', '2']
```

The last field is the string `"2"`, not the integer `2`. A successful parse tells you where fields begin and end, not that their contents satisfy the booking contract. Check the exact header, then check that each data record has three fields before unpacking it. Trim surrounding whitespace and reject empty identifiers or room names. The report accepts ASCII decimal digits for hours and requires the parsed integer to be positive. It rejects decimals such as `2.5`, signs, and scientific notation rather than trying to guess the exporter's intent.

## Put decisions in a clear order

Track accepted rows in a list and accepted booking IDs in a set. The list preserves input order; the set answers the membership question without scanning all previous accepted rows every time. Add an ID only after its row validates. A short invalid B03 followed by a valid B03 still yields a booking. After a valid B02, a later valid B02 is a duplicate: the program keeps the first valid record, even if the later record lists a different room. The [validation-order figure](../figures/README.md) shows the two ways a row can be rejected. This is a stated business rule. A real booking system may instead require the latest approved change.

A record with two fields or invalid hours can be reported and skipped. Broken quoting can leave the parser unable to identify safe row boundaries; the strict reader raises an error for cases such as an unterminated quoted field. The command treats a parsing error as a file-level failure and prints no partial report. It does not claim to detect every conceivable malformed export. The reported line number is the physical line where the record ends, not necessarily its starting line if a field spans lines.

## Before moving on

1. Explain why `line.split(",")` misreads the example. Which list element contains the comma?
2. Draw the accepted-ID set after short invalid B03 and after a later valid B03, assuming B01 and B02 are already in it.
3. If a valid B02 is followed by another B02 with noninteger hours, which diagnostic comes first under this program's rules?

Check: the comma is part of the second field; the invalid B03 does not change the set, the later valid one adds B03; field validation runs before the duplicate check.
