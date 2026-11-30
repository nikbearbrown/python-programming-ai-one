# Booking report review

## Main task

Open the [fictional booking export](../examples/bookings.csv), but do not run the program yet. Trace which rows pass, give the diagnostic and physical ending line for each rejected row, and calculate the expected total in cents on paper. Save your initial work.

1. Run the command and compare exact IDs, prices and line numbers against your trace. Explain why the quoted comma belongs to a room name.
2. In a separate copy, change the pricing condition from inclusive to strict. Predict first which price and total change, then run the tests and capture a failure. Restore the condition and confirm the repaired test passes.
3. Write one fresh test for a different failure, with its expected result before you run it. Tell a reader how to reproduce it from a separate working directory. Name one limit of the reporter's parser or output contract.
4. Only after this first attempt, ask a peer or AI for one counterexample to your explanation. Verify it on your own fixture or with the trace. Submit the suggestion, check, and what you changed (or why you did not).

## Unseen transfer

An instructor can provide the following after collecting the main task. There is no new pricing policy.

```csv
booking_id,room,hours
C21,"Print, West",3
C22,Annex,1
C21,Main Hall,7
```

Predict the accepted rooms and prices, sum the cents and name the one diagnostic. Then independently choose a one-record counterexample for an inclusive-threshold defect and describe what each implementation would return. Do not reuse software output as your expected value.
