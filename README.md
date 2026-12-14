# LGTM Studio model evaluations

How models do on the kinds of work [LGTM Studio](https://github.com/qnlbnsl/lgtm-studio) gives them, and the list Studio's model guide comes from.

## What is here

| Path | What it is |
|---|---|
| [`model-list.json`](model-list.json) | The model list: for each kind of work, the model and effort that did best, and the evidence for it. |
| [`schemas/report.schema.json`](schemas/report.schema.json) | The shape of one report. |
| [`reports/`](reports) | Reports people sent. |

## The model list

`model-list.json` is the list that ships inside Studio today, version `2026-12-08.1`.
Studio does not read it from this repository yet; it carries its own copy.

## Reports

A report says how one model did on one type of task:

```json
{"schema": 1, "model": "claude-opus-5-5", "task_type": "code_review", "score": 82}
```

It holds the model's name, the task type and a score from 0 to 100, and nothing else.
It has no conversation, no code, no file or repository name, and nothing about the person or the machine.

Sending a report is opt-in.
Studio does not send anything today.
The plan is that Studio can run an evaluation on your own computer, show you the report, and send it only if you turned that on.

How a score is worked out is not settled yet.

## Send a report by hand

Open an issue with ["Send a report"](../../issues/new/choose), or open a pull request that adds one file to `reports/`.

## Licence

MIT. See [`LICENSE`](LICENSE).
