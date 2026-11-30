# Answer key and proposed rubric

**Main task, 12 points.**

- Three points for the initial rows and total: B01 / Ceramics, East / 1600; B02 / North Room / 2200; B03 / Reading Room / 3000; total 6800 cents. A quote-delimited room containing a comma is one field.
- Three points for readable-record diagnostics and ordering: line 4 duplicate B02; line 5 two fields; line 6 invalid fractional hours; line 7 four fields. The valid final B03 is the first accepted record with that ID. Physical line numbers include the header.
- Two points for detecting the strict-threshold mutation and showing a failed-then-passing assertion. B02 would become 2400 and total 7000; changing the sum is unrelated.
- Two points for a fresh independently specified case and repeatable command. Example: a wrong header should give exit 2, a diagnostic, and no report. Relative input resolves from the chosen process directory.
- Two points for keeping the initial trace, recording the outside suggestion and checking or rejecting it with evidence. No assistant account is necessary. Score reasoning rather than tool output.

**Transfer, 5 points:** C21 / Print, West / 2200; C22 / Annex / 800; total 3000; duplicate C21 on physical line 4. One point each for the two rows, total, diagnostic and new threshold counterexample: for example a new ID at exactly three hours costs 2200 rather than 2400. Do not give this key to students before their attempt.
