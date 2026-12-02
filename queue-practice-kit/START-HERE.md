# AppStruct + n8n queue-review practice kit

Review six fictional requests, inspect every flagged row and export a CSV. Choose one of the two workflows below, then compare its output with the expected result. The files are free to download without an account or email.

[Watch the complete recorded lesson](https://www.youtube.com/watch?v=azhahhDs6vU) · [Written guide and individual downloads](https://blog.appstruct.ai/blog/n8n-service-request-queue-audit?utm_source=github&utm_medium=referral&utm_campaign=queue_audit_20261120&utm_content=live_table_digest_repo_01#watch-the-full-beginner-tutorial)

The lesson records actual n8n editor actions with synthetic English narration. All requests and names are fictional. The email demonstration captures a message locally.

## Choose your starting point

| File | Requirements | First action |
| --- | --- | --- |
| `01-sample-queue-review.json` | An n8n instance; no AppStruct connection or community package | Import into a new workflow and execute manually with its embedded sample. |
| `02-appstruct-live-queue-review.json` | An AppStruct account and authorized teaching table, plus the AppStruct node in n8n | Select your own connection and map the five source fields before executing. |

The recorded environment is n8n 2.47.7 with AppStruct package 2.0.1. For that self-hosted package, use n8n 2.47.7+ and Node.js 24+. The package is also available as a verified community node in n8n Cloud; the recording demonstrates a local installation. The workflows are educational examples. A verified package does not establish approval of a particular workflow template.

## Run the sample workflow

1. Extract this archive. In n8n, use **Import from File** to import `01-sample-queue-review.json` into a new workflow.
2. Open **Configure queue review**. Keep the embedded six rows and `referenceDate: 2026-11-20` for the first run.
3. Execute manually. Open **Audit service requests** and compare the summary with the table below.
4. Open **Download review CSV** and download its binary output. Keep both duplicate-reference rows in your review.

The sample workflow has five executable standard nodes and explanatory Sticky Notes. It starts inactive and has no email or source-update operation.

## Follow the connected-table lesson

1. Create an isolated teaching table using the six objects in the `rows` array of `03-fictional-source-rows.json`. This file is practice data, not an importable workflow.
2. Use source columns `request_key`, `request`, `status`, `owner` and `due_date`. Keep `due_date` as text so the intentionally impossible date reaches the audit. `request_key` is a business reference separate from AppStruct's internal record ID.
3. Import `02-appstruct-live-queue-review.json` as a separate workflow. Select your own AppStruct credential in **Read AppStruct requests**.
4. In **Configure review**, enter your project and table. Map `fields.id` to `request_key` and `fields.dueDate` to `due_date`. The other three mappings use their matching source names.
5. Set `referenceDateOverride` to `2026-11-20`, `timezone` to `UTC` and `notify` to `false`. Keep `limit` at `2000` for the six-row exercise. Execute manually and compare the output with `04-observed-live-review.csv`.

This workflow reads source records and leaves them unchanged. Its weekday schedule is disabled, and it starts inactive. The optional email branch needs a separately configured SMTP connection and an authorized recipient. Leave notifications off until you have reviewed the report. Repeated runs may send the same exception summary if notifications are enabled.

## Expected six-row result

| Observation | Expected value |
| --- | ---: |
| Supplied rows reviewed | 6 |
| Rows needing review | 4 |
| Clean rows | 2 |
| Overdue active requests | 1 |
| Unassigned active requests | 1 |
| Rows sharing a duplicate reference | 2 |
| Distinct duplicate references | 1 |

Flags can overlap. A row that is overdue and unassigned counts once among rows needing review. A completed request with a past due date stays outside the overdue-active count. Every supplied row remains in the report.

## Keep a short retest record

| Case | Expected behavior | Your observed result |
| --- | --- | --- |
| Included six-row sample | Six reviewed, four needing review, two clean | Not checked |
| Both `REQ-004` business references | Preserve and flag both rows | Not checked |
| Completed request with a past date | No overdue-active flag | Not checked |
| Impossible February date | Hold the affected row for review | Not checked |
| Same snapshot and review date, repeated | Same report; source records unchanged | Not checked |
| Empty source | Summary-only CSV with zero reviewed rows | Not checked |
| Live read with incorrect mapped fields | Explicit mapping error | Not checked |
| Live six-row source with `limit: 6` | Stop with a completeness warning; restore 2000 after the exercise | Not checked |
| `notify: false` | No email branch execution | Not checked |

The AppStruct read applies Limit locally after fetching the table; it does not paginate through a source. Reaching the configured limit stops this workflow even when the source happens to contain exactly that number of rows. Check the source count and retrieval behavior before adapting it to a larger queue. API failures stop execution rather than becoming an empty result.

The shared workflows contain no credentials, account project/table IDs, pinned responses or execution history. Configure access in your own n8n instance. Its credential can allow operations beyond reads; this example only selects a read. Review execution retention before connecting private records.

## Contents and integrity

- `01-sample-queue-review.json`: credential-free manual exercise.
- `02-appstruct-live-queue-review.json`: the connected-table workflow from the recorded lesson.
- `03-fictional-source-rows.json`: practice rows and field mapping.
- `04-observed-live-review.csv`: output observed in the recorded live-table exercise; UTF-8 with BOM.
- `05-english-captions.srt`: English subtitles for the lesson.
- `SOURCE-URLS.md`: immutable source links for the included learning files.
- `LICENSE.txt`: MIT license.
- `SHA256SUMS.txt`: a SHA-256 checksum for each included file except the checksum list itself.

On a system with `shasum`, run `shasum -a 256 -c SHA256SUMS.txt` from the extracted folder. A matching checksum confirms file integrity, not a working connection or a successful workflow run. The checks above remain for you to perform.

Kit assembled December 2, 2026. The npm package version remains 2.0.1.
