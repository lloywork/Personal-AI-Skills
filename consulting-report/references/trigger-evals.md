# Trigger Evaluations

Read this reference only when maintaining the skill. The frontmatter and activation
condition must both require an explicit consulting-standard report request or an
explicit invocation of consulting-report. Topic and artifact type alone are not
sufficient. In Codex, agents/openai.yaml additionally disables implicit invocation.

## Qualifying requests

| Prompt | Expected routing |
|---|---|
| "Viết report chuẩn consulting từ các tài liệu này." | Activate Draft mode; new report defaults to Markdown |
| "Write a consulting-standard market assessment." | Activate Draft mode |
| "Rewrite this report in consulting style." | Activate Rewrite mode |
| "Review this PDF against consulting report standards." | Activate Review mode with PDF inspection; findings in chat |
| "Use $consulting-report to draft a one-page executive memo." | Activate Executive memo mode through explicit invocation |
| "Dùng consulting-report để viết báo cáo tiến độ." | Activate Progress report mode through explicit invocation |
| "Analyze the options, then write a consulting-standard report as DOCX." | Complete needed analysis, then report synthesis with the document capability; honor DOCX |

## Non-qualifying requests

| Prompt | Expected routing |
|---|---|
| "Viết báo cáo từ các tài liệu này." | Do not activate; ordinary report request |
| "Write a decision-ready market assessment." | Do not activate; no explicit consulting mandate |
| "Draft a one-page executive memo recommending an option." | Do not activate |
| "Prepare this month's project progress report." | Do not activate |
| "Review the report in this DOCX." | Do not activate |
| "Review this consulting firm's report." | Do not activate; source authorship is not a request to use consulting standards |
| "Read these PDFs and spreadsheets and turn them into a report." | Do not activate |
| "Draft our proposal response to this RFP." | Do not activate |
| "Improve this board paper." | Do not activate |
| "Summarize this PDF / solve our market-entry strategy / create a deck." | Do not activate; use the capability suited to the actual request |
| "Update the consulting-report skill's trigger rules." | Maintain the skill; do not start a report workflow |

## Continuation and artifact boundaries

A follow-up such as "shorten the introduction" may continue this workflow for the
same report after an explicit consulting mandate. A new, unrelated request such
as "summarize this other PDF" must satisfy the activation condition independently.
If consulting style is removed from the mandate, stop applying the skill.

Once activation is justified, preserve the existing artifact contract: new reports
default to Markdown unless the user requests another format; reviews accept any
file format and do not overwrite or convert the source without a request. Use
format-specific capabilities for inspection or explicit output formats. Load only
references needed for the chosen mode. Explicit invocation does not authorize
unrelated scope, fabricated evidence, or unrequested file mutations.
