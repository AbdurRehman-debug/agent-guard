# Technical viva questions for team rehearsal

1. Why is six-class step classification different from trajectory-level risk detection?
2. Why is Macro-F1 more informative than accuracy on these labels?
3. Why were the main, validation and real-world files kept separate?
4. What is the distinction between `risk_origin_step`, `affected_steps` and `step_id`?
5. What does the provisional Safe-label assumption mean, and how could it bias results?
6. How does a trajectory-group split reduce leakage?
7. Why compare Logistic Regression, LinearSVC and ComplementNB?
8. How were LinearSVC C and the model selected without using the test set?
9. Why is exact-step F1 not the same as the official HINTBench localization score?
10. What did the previous-step experiment show in this run?
11. What are the main false-positive and false-negative risks?
12. What evidence is still required before describing this as a benchmark reproduction or deployment-ready system?

Answers should be prepared by the team in their own words, with reference to the executed notebook and report.
