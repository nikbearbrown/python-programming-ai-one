# 2. Define a function with a contract

The center adds another room. The rate is the same. You could copy the calculation into each room handler, but then a policy correction must reach both copies. Put pricing in a function and specify its input and output before writing the function body.

## Decide who does which job

The contract for price_cents is: take one positive integer count of hours, return a price in integer cents, and reject anything else with ValueError. It does not read files, print results or guess whether an input such as 2.5 should round up. A later parser will decide whether a string written in a file is valid before calling it.

```python
def price_cents(hours):
    """Price one booking; hours is a positive integer."""
    if type(hours) is not int or hours < 1:
        raise ValueError("hours must be a positive integer")
    return 800 * hours - (200 if hours >= 3 else 0)
```

The parameter name belongs to the call. return gives a value back to the caller and ends the function; print writes text but does not return an amount you can sum. The expression in parentheses selects the reduction. The contract uses an exact type check for this exercise: although isinstance(True, int) is true in Python, a Boolean answer is not a number of booked hours. The order of the validation matters: Python stops evaluating or when its left side is true, so it does not try to compare a string to the integer 1. If this is your first function, write a plain if block and run the same tests before trying the conditional expression.

## Turn the contract into small tests

Calculate the expected values independently from the rule; do not copy them from the current program.

```python
assert price_cents(2) == 1600
assert price_cents(3) == 2200
assert price_cents(4) == 3000
```

These isolate price behavior before you read a single CSV row. A successful call on 3 tests the inclusive boundary. A separate check must verify the failure mode: try calling the function with 0 in a REPL, and confirm you see ValueError rather than a money value. The companion tests use unittest to retain these cases as runnable checks. The asserts above are tests, not a substitute for the explicit input-validation branch.

For a review with another person or assistant, first save your prediction and the reason for choosing the boundary inputs. Ask for one missing test case, not a rewrite of the function. When a suggestion arrives, decide whether it follows the policy and write its expected result yourself before adding it.

## Before moving on

1. Why can't the function total bookings if it only prints the price?
2. Should price_cents("3") return 2200? Defend your answer using the contract.
3. Can a single test with four hours distinguish a per-booking reduction from an incorrectly implemented rule that subtracts 200 only starting at four hours?

Check: the caller needs a returned amount; the string violates the contract and belongs to parsing; no, it must also exercise exactly three.
