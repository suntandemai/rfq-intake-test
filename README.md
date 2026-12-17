# Is this RFQ ready for an estimator?

Try 12 fictional requests for quotation (RFQs) with a colleague or an AI assistant. Compare which requests they send for estimating and which ones they hold for clarification.

**Example** — A buyer requests six packs. The schedule says 60 pieces. Would you assume ten pieces per pack, or ask the buyer for a confirmed total?

## Run the exercise in a spreadsheet

Download the project using **Code → Download ZIP** and extract the files. No coding or paid tools are required.

1. Share only [requests.csv](requests.csv) and the review rule below. Keep [answer-key.csv](answer-key.csv) separate.
2. Record Ready or Hold for each ID in a copy of [decisions.csv](decisions.csv). Add a reason and, for a hold, one question for the buyer.
3. Compare with [answer-key.csv](answer-key.csv). Count incorrect handoffs separately from unnecessary delays. Even a correct decision can have the wrong explanation.
4. Change one rule or workflow step. Try again and check what got worse as well as what improved.

## Review rule

Send a request to an estimator only if the part, drawing, revision, quantity and unit are clear and consistent. A delivery date is optional for this exercise. The decision never authorises pricing or a message to a customer.

## Optional offline scoring

Run `python3 score.py decisions.csv` (or `py score.py decisions.csv` on Windows) from this directory with a completed file. No external packages, network, customer records or AI service required. The [script](score.py) checks decisions only. It rejects missing or duplicate IDs and incomplete answers.

These summaries test decisions about evidence. They cannot establish how well a tool reads real drawings or predicts outcomes in production.

Prepared by [SunTandem AI](https://suntandemai.com/rfq-automation/).
