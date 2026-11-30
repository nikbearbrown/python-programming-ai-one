# 1. Trace expressions and decisions

The community center charges 800 cents for each whole hour, with 200 cents off a booking of at least three hours. The booking clerk shows you a three-hour charge of 2400 cents. Before editing anything, write the bill you expect and explain the words that determine whether the reduction applies.

## Work one example with a pencil

For three hours the base price is 3 × 800 = 2400 cents. “At least three” includes exactly three, so subtract 200 once. The correct charge is 2200 cents. With two hours the base is 1600 cents and no reduction applies. With four hours, the result is 3000, not 2400: the policy says one flat reduction, not a new lower hourly rate.

Keep money in integer cents in this exercise. Addition and multiplication on integers preserve exact cents. Convert to a display format only after computing. A decimal-looking price on the screen is still a presentation choice, not the value the program should accumulate.

## Predict, run, explain

Type the example below. Before you run it, predict the output for hours = 2, 3, and 4, changing one input at a time.

```python
hours = 3
charge = 800 * hours
if hours >= 3:
    charge = charge - 200
print(charge)
```

The first assignment gives a name to a value. The multiplier uses the latest value of hours. The condition evaluates to True or False. Python executes the indented assignment only when the condition is true. The print statement is outside the branch, so it runs either way. In an assignment, Python evaluates the right-hand expression first: charge on the right still refers to the base cost.

Now replace >= with >. Compare the two traces:

| hours | base | condition hours > 3 | result with > | expected |
|---:|---:|---|---:|---:|
| 2 | 1600 | False | 1600 | 1600 |
| 3 | 2400 | False | 2400 | 2200 |
| 4 | 3200 | True | 3000 | 3000 |

One test at two hours and one at four can leave the error unnoticed. A boundary test should turn a word such as “at least” into an input that changes the answer. File input and invalid values come later; here, hours is a known positive whole number.

## Before moving on

1. Under “more than three hours,” what should this program charge for three hours? Which operator changes?
2. If the print statement moved inside the indented branch, what would happen when hours = 2?
3. For five hours with a flat reduction of 200 cents, predict the output without running Python.

Check: 2400 cents and >; nothing would print; 3800 cents.
