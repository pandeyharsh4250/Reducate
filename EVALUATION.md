# Evaluation

Change tested: meaning-only search (before) vs meaning + keyword search (after).

| Measure | Before: semantic | After: hybrid |
|---|---|---|
| Accuracy | 19/25 (76%) | 20/25 (80%) |
| Easy | 8/10 | 7/10 |
| Hard | 6/10 | 8/10 |
| Not in document (refused) | 5/5 | 5/5 |
| Made something up | 3/25 | 2/25 |
| Average time | 24.4 s | 20.9 s |
| Memory (models + Python) | 2.88 GB | 2.88 GB |

Hybrid fixed Q16 and Q17, but lost Q9, and Q3 went from a refusal to an invented answer. One run of 25 questions is too small to prove hybrid is better. The speed difference may not be caused by the search method.

Scoring: answers were marked by reading them; the automatic keyword score overcounted. "Made something up" means stating something the PDF does not support. Q14 accepts 7 or 7.5 because the PDF gives both.

## Three worst failures (hybrid)
1. **Q3:** said theory exams are weighted 50%; correct is 60%. The "Theory Courses" heading ends page 20 and its figures start page 21, so splitting by page likely separated them. Fix: let chunks cross page breaks.
2. **Q13:** said Semester V has 3 credits; correct is 22. The semester table (page 26) was not retrieved. Q12 failed similarly. Fix: extract tables whole, with the semester heading on the total row.
3. **Q7:** said 3 credits for Professional Electives; the total is 18. Page 15 was not retrieved, and the model gave the per-course value. Fix: retrieve more passages and ask it to distinguish totals from per-course values.
