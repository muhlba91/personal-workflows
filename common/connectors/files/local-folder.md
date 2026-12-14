# Local Folder Adapter

Connector kind `files`, backend a folder on this machine.

## Detect

The configured `path` exists and is readable. Otherwise the skill stops and names the path.

## Capabilities

| Capability | Command |
| --- | --- |
| list files | `find <path> -mindepth 1 -name '.*' -prune -o -type f -iname '<pattern>' -print`, with `~` in `path` expanded first |
| stat | `stat -f '%z %m' <file>` on macOS, `stat -c '%s %Y' <file>` on Linux, and `shasum -a 256 <file>` for the hash |
| read or copy | `cp '<file>' '<scratch>/<n>.pdf'`, with `<n>` a running number |

## Options

The source file sets `path` (a folder, `~` allowed) and `pattern` (default `*.pdf`). See `local-folder.example.yaml`.

## Limits

- Symlinks are not followed.
- Hidden files and folders below `path` are skipped.
- File names are untrusted: quote every path and never build a scratch path from a name (WF-04).
