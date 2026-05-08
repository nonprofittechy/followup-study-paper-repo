# FETCH Follow-Up Question Experiment — Summary Tables

**Experiment**: 200 synthetic "classification-flip" scenarios across 10 legal-category swap pairs.
Each scenario has an ambiguous opening query (expected initial classification A) and a hidden clarifying
fact (expected final classification B). The two-step provider classifies the opening query, checks whether
any generated follow-up question matches the hidden fact, and if so re-classifies with the fact supplied
as a `FollowUpAnswer`. All correctness metrics are at the **top-level category** level.

---

## Table 1 — Overall Results

$$
\begin{array}{lrr}
\hline
\textbf{Metric} & \textbf{Count} & \textbf{\%} \\
\hline
\text{Total scenarios} & 200 & 100.0 \\
\text{Initial classification correct} & 154 & 77.0 \\
\text{Follow-up question matched (coverage)} & 138 & 69.0 \\
\hline
\multicolumn{3}{l}{\textit{Of 138 matched scenarios:}} \\
\quad\text{Final classification correct} & 90 & 65.2 \\
\quad\text{Top-level label changed after follow-up} & 19 & 13.8 \\
\hline
\multicolumn{3}{l}{\textit{Impact on initially-wrong cases (}n=46\text{):}} \\
\quad\text{Got a relevant follow-up question} & 36 & 78.3 \\
\quad\text{Correctly reclassified after follow-up} & 18 & 50.0 \\
\hline
\end{array}
$$

---

## Table 2 — Outcome Matrix (matched scenarios only, $n = 138$)

$$
\begin{array}{llrr}
\hline
\textbf{Initial} & \textbf{After follow-up} & \textbf{Count} & \textbf{\% of matched} \\
\hline
\text{Correct} & \text{Correctly flipped to expected final category} & 72 & 52.2 \\
\text{Correct} & \text{Unchanged (follow-up neutral; still correct)} & 26 & 18.8 \\
\text{Correct} & \text{Changed to \emph{wrong} category (true degradation)} & 4 & 2.9 \\
\text{Wrong}   & \text{Rescued: correctly flipped to expected final} & 18 & 13.0 \\
\text{Wrong}   & \text{Still wrong after follow-up} & 18 & 13.0 \\
\hline
\multicolumn{2}{l}{\textbf{Net impact (rescued $-$ truly degraded)}} & \mathbf{+14} & \\
\hline
\end{array}
$$

*Note: follow-up is 4.5$\times$ more likely to rescue a wrong classification than to corrupt a correct one.*

---

## Table 3 — Unmatched Scenarios ($n = 62$)

$$
\begin{array}{lrr}
\hline
\textbf{Situation} & \textbf{Count} & \textbf{\% of unmatched} \\
\hline
\text{Initial correct, no question generated (missed opportunity)} & 52 & 83.9 \\
\text{Initial wrong, no question generated (double failure)} & 10 & 16.1 \\
\hline
\end{array}
$$

---

## Table 4 — Per-Pair Breakdown

$$
\begin{array}{lrrrrrr}
\hline
\textbf{Swap Pair} & n & \textbf{Init.} & \textbf{Init.\%} & \textbf{Matched} & \textbf{Cov.\%} & \textbf{Final\%} \\
\hline
\text{custody\_vs\_support}       & 20 & 20 & 100.0 & 17 & 85.0  & 100.0 \\
\text{domestic\_violence}         & 20 & 20 & 100.0 &  2 & 10.0  & 100.0 \\
\text{dui\_vs\_dmv}               & 20 & 20 & 100.0 & 20 & 100.0 & 90.0  \\
\text{tenant\_vs\_landlord}       & 20 & 19 & 95.0  & 19 & 95.0  & 94.7  \\
\text{debtor\_vs\_creditor}       & 20 & 16 & 80.0  & 11 & 55.0  & 72.7  \\
\text{employee\_vs\_employer}     & 20 & 16 & 80.0  & 18 & 90.0  & 61.1  \\
\text{employment\_admin}          & 20 & 13 & 65.0  &  4 & 20.0  &  0.0  \\
\text{bankruptcy\_vs\_collections}& 20 & 10 & 50.0  &  9 & 45.0  & 88.9  \\
\text{injury\_location}           & 20 & 20 & 100.0 & 19 & 95.0  & 26.3  \\
\text{criminal\_vs\_restraining}  & 20 &  0 &  0.0  & 19 & 95.0  & 15.8  \\
\hline
\textbf{Overall}                  & \mathbf{200} & \mathbf{154} & \mathbf{77.0} & \mathbf{138} & \mathbf{69.0} & \mathbf{65.2} \\
\hline
\end{array}
$$

*Columns: Init. = initial correct count; Cov.\% = question coverage; Final\% = final correct \% among matched.*

---

## Table 5 — Notable Failure Modes

$$
\begin{array}{lp{8cm}r}
\hline
\textbf{Pair / Direction} & \textbf{Failure pattern} & \textbf{Count} \\
\hline
\text{criminal\_vs\_restraining} & Model consistently returns ``General Litigation $>$ Stalking Orders'' regardless of relationship context; neither Criminal Law nor Family Law labels are produced & 19/19 \\
\text{employment\_admin} & Model ignores administrative hearing signals even when explicitly told a state-agency hearing is scheduled; stays on Labor \& Employment & 4/4 \\
\text{injury\_location BtoA} & Follow-up confirming contractor/off-clock status does not flip classification from Workers' Comp to Personal Injury & 14/19 \\
\text{domestic\_violence} & FETCH rarely generates a question probing for abuse history (10\% coverage), so the flip opportunity is almost never created & 18/20 \\
\hline
\end{array}
$$

---

## Table 6 — Error Summary

$$
\begin{array}{lr}
\hline
\textbf{Error type} & \textbf{Count} \\
\hline
\text{Initial misclassification (opening query alone)} & 46 \\
\text{No relevant follow-up question generated} & 62 \\
\quad\text{of which: initial already correct (missed flip opportunity)} & 52 \\
\quad\text{of which: initial wrong (double failure)} & 10 \\
\text{Question matched but final classification still wrong} & 48 \\
\quad\text{of which: truly degraded (changed to wrong category)} & 4 \\
\quad\text{of which: failed to flip (stayed at initial)} & 26 \\
\quad\text{of which: rescued attempt but wrong final} & 18 \\
\hline
\end{array}
$$
