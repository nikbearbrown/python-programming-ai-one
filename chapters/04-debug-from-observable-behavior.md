# 4. Debug from observable behavior

The total looks plausible: 7000 cents. A colleague suggests rounding every booking before summing. You have no rounding step to fix. Write down the expected rows, then find the first difference.

| Accepted ID | Hours | Rule-based expectation (cents) | Result if the condition is > rather than ≥ |
|---|---:|---:|---:|
| B01 | 2 | 1600 | 1600 |
| B02 | 3 | 2200 | 2400 |
| B03 | 4 | 3000 | 3000 |
| Total | | 6800 | 7000 |

The report has two separable questions: which records got through, and what amount did each receive? If the IDs disagree, first inspect shape checks and duplicate policy. If the IDs agree and only the three-hour amount differs, audit the threshold. Changing the total expression is unlikely to fix a row-level decision.

## Catch the failure before repairing it

In a disposable copy, replace the inclusive threshold in the pricing function with a strict one. Run the tests. The boundary assertion should fail, and the report fixture should fail on its B02 amount. Now revert just that one operator and rerun. A test that passes both versions does not detect this particular fault. Keep the known-good source and the intentionally defective experiment separate.

A trace does not need a debugger. In a temporary experiment, add one diagnostic after validating hours and before returning the amount: print the hours, whether the discount condition is true, and the resulting price. For a three-hour booking, the correct trace has true and 2200. Avoid printing raw records in a real system; this exercise is synthetic. Remove the trace from the final command or keep it behind a deliberate debug option rather than contaminating report output.

## Keep diagnosis separate from assistance

Write a two-line prediction before consulting someone else: which field will differ first and which test would refute your diagnosis? Ask a peer or AI assistant for one alternative cause. Test it against the same expected IDs and amounts, record the result, and revise only what the evidence supports. If you ask an assistant to patch everything before capturing the failure, you may lose the clue that made the repair verifiable.

## Before moving on

1. Why would a fixture containing only two-hour and four-hour bookings miss this bug?
2. What changes in the output if B02 at six hours incorrectly replaces the three-hour B02?
3. The total is 6800 but the report skipped an invalid row without warning. What test would catch it?

Check: neither input is at the boundary; the price rises from 2200 to 4600, raising the total to 9200; check the exact diagnostic line/status as well as totals.
