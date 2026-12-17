# Session 1: Problem first

## The four attempts
1. Asking the LLM with no information: it invents answers with full confidence.
2. Putting one document in the system message: correct when the answer is in it, otherwise it guesses or says "I don't know".
3. Sending all documents every time: correct, but input tokens grow about 200 times and time grows, Arabic costs more tokens.
4. Asking it to book something: it says "Done!" and nothing is saved.

## Requirements that came out
- R-1: the answer must come from the source's own information.
- R-2: give the model the information, and let it say "I don't know".
- R-3: send only the parts that answer the question.
- R-4: tools look at real data and act only after confirmation.

## Cost
Almost all the money is in input tokens. At 9,000 questions a month, attempt 2 cost $1.76 and attempt 3 cost $203, 116 times more for the same answer.

## Two kinds of failure
- Knowledge from documents: solved by RAG (attempts 1, 2, 3).
- Actions on live data: solved by tool calling (attempt 4).
Together, when the model picks the tool step by step, that is an agent.

Key idea: fluent is not the same as true.
