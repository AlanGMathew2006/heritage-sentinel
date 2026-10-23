# Question (Lab P1): If you swapped the problem file, did the planner need to change, Why or why not?

For my toy problem file, I made into a scenario of the steps necessary to be prepared to take a test. As I ran the toy problem file in main.py using the unmodified bfs search in planner.py, I concluded that I didn't need to change anything in planner.py. This is because the bfs search in planner.py only relies on a generic state, a goal condition, a funtion that lists all the available actions, and a function to apply the actions. Furthermore, this shows that bfs search is not tied to a particular domain like the heritage restoration or the toy problem. Instead the algorithm solely explores the state space using the abstract fields.

# Question (Lab P2): What did test_no_solution_returns_none catch that you didn't expect?

In my case for the test_no_solution_returns_none function did actually return none when running by bfs_search to show that there is an unreachable goal rather than an infinite loop to search for possible paths.

# Question (Lab P3): What did you see in the hidden-trap experiment, and why?

During the hidden-trap experiment, when adjusting the variables to use set, the restoration plan generated different plans each itteration and wasn't as consistent as before. This is because Python can iterate over a set in a different order as the strings are hashed randomly.

# Question (Lab P3): Your Lab 2 oracle was correct when you wrote it. What does its failure here tell you about tests over time?

The failure of the oracle here told me that Lab 2 was only checking for prerequisites nad completeness which made it approve a plan that was valid under the old requirements. However, the old oracle was not familiar with the new implementation of the tranche-cost rule showing that the tests are only valid at the time they were created. This means that tests decay over time and as new implementations are made, the tests should be updated as well.

# Question (Lab P4): Why does the whileloop always terminate? What quantity grows each pass, and what bounds it?

The whileloop always terminates because it only loops whhile new conclusions are being added to the known set but there is only a finite number of symbols. Furthermore, the quantity that grows each pass is the known set and it is bounded by those symbols in facts and clauses.

# Question (Lab P4): Why does explain call sorted(premises)

Explain calls sorted(premises) becuase then the proof lines would be generated in a consistent, deterministic order which would ensure stable testing.

# Question (Lab P4): You’ll see the proofs can differ because different rules may derive the same symbol, and whichever rule fires first gets recorded. Write one sentence explaining why this matters for a rejection log that someone might be audited against.

Clause order matter for audit logs because whichever rule fires first determines the recorded reason, which can change how a rejection is explained durign an audit.

# Question (Lab P4): Try to write a rule that rejects a report with severity major but no damage listed. Why can't you express it as a Horn clause? What would you have to add to the system, and what does it cost?

You can't express this rule as a Horn clause because it depends ot the abscence of a damage fact, and to support that you would need to implement a way to check that not finding a fact would prove as evidence that the fact is false to the system. This would in return cost more complexity and more expensive inference.

# Question (Lab P5): Predictions

- a-odd1: quaratined
- a-odd2: accepted
- a-odd3: rejected
- a-bad1: rejected
- a-bad2: quaratined

My predictions were correct for a-odd1 and a-bad1, but not for the res. The pipeline quaratines all 3 of the the a-odd reports which makes sense as it supposed to first pass the logical check but since its liklihood is below the threshhold, it is not rejected but needs review. Whereas, a-bad1 and a-bad2 are correctly rejected because of the rot on stone and marble is not a recognized material which are logically invalid reports.

# Question (Lab P5): Independence

One real dependency the model ignores is that it may miss the relationship between two damage types such as crack and loose base. This is because in real reports, one damage type being evident makes the other damage type more likey. Therefore, the model can misestimate how unusualt that combination is and quaratine it.

# Question (Lab P5): Parameters

There is 4 paramaters for material probability ( 4 free parameters as all 5 material categories must sum up to 1), 25 parameters for damage type probabilities ( 25 free parameters = 5 damage types x 5 material categories x 1 parameter for each binary probability), and 6 parameters for severity probability ( 3 damage count buckets x 2 parameters for three severity categories) which amounts up to 35 parameters. With 400 reports reference reports, that woulld mean that there is about 11 reports for each parameter which is enough to get a rough estimate as they average. However, with 40 reports, the problem would be that there is no varaition to get an average making the estimate more sparse and unreliable.

# Question (Lab P5): Smoothing

A realistic production situation that would trigger the same failure would be a new or very rare type of damage report could get probability 0 and be incorrectly flagged or rejected.

# Question (Lab P5): Calibration

The gap is small because both datasets were generated by the same small process while the model itself was simple and smoothed. The gap could grow larger if the test data came from a different process that contained more rare cases or if the model had been fit using much less data.

# Question (Lab P5): Quaratine vs reject

The system pipeline would quaratine it rather than rejecting because since it is unusual but logically valid, it would pass the logic gate but its liklihood would be less than the threshhold. If missing a true discovery was worse than letting through a typo, I w ould lower the threshhold so fewer reports are quaratined and be reviewed by actual humans. However, the cost would be that more unusual reports would pass the gate.
