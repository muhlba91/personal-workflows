# Spark Adapter

Connector kind `mailbox`, backend the Spark CLI (`spark`). Spark Desktop must be running.

## Detect

`spark accounts` succeeds. Otherwise the skill stops and says that Spark Desktop must be running.

## Capabilities

| Capability | Command |
| --- | --- |
| list messages | `spark emails --json --filter "has:attachment after:YYYY/MM/DD" --page N <folder>`, once per account address, or with the configured `folder` when `accounts` is empty; read pages until one is empty |
| read message | `spark thread --json <message-id>` |
| list attachments | the Attachments table of `spark thread`, with the attachment ID |
| fetch attachment | `spark attachment <id> --stream > '<scratch>/<id>.pdf'` |
| trash | `spark action moveToTrash <message-id>...` |

## Options

The source file sets `accounts`, the account addresses to scan, where empty means all. It also sets `folder`, default `Inbox`, appended as `<account>:<folder>` for a named account. See `spark.example.yaml`.

## Limits

- Access is per account. Listing, reading and attachment fetch work at read-only access; `moveToTrash` needs triage access and is refused below it.
- `moveToTrash` moves the whole thread of each ID. Offer it for a thread only when every attachment of every message in it is filed or ignored, and list all its message IDs for approval.
- Attachment names come from the sender: never build a scratch path from one (WF-04).
- `after:` takes a day (`yyyy/MM/dd`), not a time, and includes that day (checked 2026-11).
- Spark caches downloaded attachments in its own app container. Deleting the scratch directory does not clear that cache.
- The attachment ID in `spark thread` differs from the message ID; the Attachments table also gives the MIME type.
- `spark thread` prints every message of a thread, each with its own `ID:` line and its own Attachments table. A forward or reply repeats the attachments under a new message ID and attachment ID, so dedupe by hash.
- A table row is `ID`, `Name`, `Size`, `MIME Type`, `Path`. The name holds spaces, the size is decimal for large files (`1.9 MB`), and the path reads ``(not downloaded, use --download-attachments or the `attachment` command)`` until fetched. Match the columns by their two-space gaps and do not require a path.
- A PDF has MIME type `application/pdf` or a name ending in `.pdf` in any case (`.PDF`). Count signatures (`smime.p7s`), calendar files and images as other attachments.
- A listed message can carry no PDF, so a candidate count of zero per message is normal; check that the total PDF count equals the sum over all tables before filing.
