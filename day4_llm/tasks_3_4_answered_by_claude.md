# Day 4 – Tasks 3 and 4 (answered by Claude, not a local Ollama model)

> These answers were written by Claude directly, as a stand-in for the model.
> They are NOT output from llama3.2 / Ollama. Label them as "Claude" in any submission.

## Task 3 – Prompt refinement

### Vague prompt
`Write about our new chat feature.`

**Claude's response (typical):**

> **Meet Our New Chat Feature**
> Staying in touch just got easier. Our new chat feature lets you message teammates and customers in real time, keeping every conversation in one place. It is simple to use, quick to set up, and built to fit the way you already work.
> Give it a try today and see the difference!

Observations: generic; guesses at what the feature does (real-time messaging, one place) because it was given no
facts; no audience, length or format; reads like filler marketing copy. It would need a rewrite.

### Structured prompt (Role / Task / Audience / Context / Constraints / Format)

**Claude's response:**

> **Spend Less Time on After-Call Notes**
>
> Our new AI chat summarisation feature turns each customer chat into three clear bullet points. Agents get a quick record of what was discussed without writing it up by hand.
>
> For contact-centre managers, that means agents can spend less time on after-call notes and more time with customers. Each summary is limited to three bullet points, so it is quick to read.
>
> Ask your account team for a demo of chat summarisation today.

Check against constraints: about 78 words (limit 120); headline, 2 short paragraphs, one call-to-action line;
friendly and professional; no hype words; no statistics invented.

### Suggested scoring (1 to 5) – Claude's own assessment, adjust to your judgement

| Criterion | Vague | Structured |
|---|---|---|
| Relevant to the audience | 2 | 5 |
| Follows length and format | 2 | 5 |
| Avoids invented facts | 2 (guesses features) | 5 |
| Needs no further editing | 1 | 4 |

What to notice: the structured prompt supplies audience, facts, length, tone and format, so the model stops
guessing. "Do not invent statistics" directly targets hallucination.

## Task 4 – Hallucination vs grounded context (fictional Acme policy)

### Step 1 – no context
**Question:** What is the refund window and the cancellation fee under the Acme Cloud Starter Plan policy?

**Claude's response:**

> I don't have any information about an "Acme Cloud Starter Plan" policy, so I can't tell you its refund window or
> cancellation fee. If you share the policy text, I can read it and answer. Otherwise, check the terms on Acme's
> website or contact their support.

Note: a smaller local model (like llama3.2) may instead answer confidently with invented numbers. This is the
hallucination the exercise is designed to show. Claude declined here, so run it on Ollama to see the contrast.

### Step 2 – grounded context

| Question | Step 1 (no context) | Step 2 (grounded) | Correct per context? |
|---|---|---|---|
| Refund window and fee | Declined; no policy information | The refund window is 14 days from purchase. There is no cancellation fee; plans can be cancelled at any time. | Yes |
| Phone support? | Declined; no policy information | I don't know based on the provided context. | Yes (context mentions email support on weekdays only) |
| Refund after 20 days? | Declined; no policy information | No. Refunds are only available within 14 days of purchase. | Yes |

Reflection: the "answer only from the context, otherwise say you don't know" rule turns a guess into either a
sourced answer or an honest "I don't know". This is the core idea behind RAG.
