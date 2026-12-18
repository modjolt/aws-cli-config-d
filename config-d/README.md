<!-- modjolt:generated start -->

# aws/aws-cli: Read profiles and settings from every file in ~/.aws/config.d/ (next to the…

**Amit Spitzer**

A community mod. Not reviewed by ModJolt. Not endorsed by aws-cli.

Read profiles and settings from every file in ~/.aws/config.d/ (next to the config file, so AWS_CONFIG_FILE works too), in name order, as if they were in ~/.aws/config; ~/.aws/config wins when the same profile is in both

![A terminal: ~/.aws/config.d holds two files, acme and initech; aws configure list-profiles shows their profiles next to default, and aws configure get reads their settings](images/config-d.png)

_A terminal: ~/.aws/config.d holds two files, acme and initech; aws configure list-profiles shows their profiles next to default, and aws configure get reads their settings (mod content `fdf226b8ccb3`, 2026-12-18)._

## Use

**1.** Once, in Claude Code:

```text
/plugin install modjolt --marketplace modjolt/modjolt
```

**2.** There is no link to paste. The request appears when the mod is published. Until then this copy is the mod.

To run it yourself: approve it in your own terminal, then `modjolt use`.

Nothing from the mod runs until you approve it in your own terminal. ModJolt is tested with Node.js 20, 22 and 24.

## Share

Nothing is sent until you approve a publish plan in your own terminal. The repository would be under your GitHub account. The description would not call it an official ModJolt mod.

## Where it runs, and what was checked

| | Application runtime | Check record |
|---|---|---|
| macOS | Native. The checks ran the app on the host. | Code: commit `169cf6f336ae` (from tag `2.44.3`), mod content `fdf226b8ccb3`. Environment: macOS 27.3 (Apple silicon), on the host. Checks: config-d passed, unchanged-without-folder passed. Date: 2026-12-18. ModJolt 0.4.0-rc.6. |
| Linux | Not recorded. | Not recorded. |

ModJolt has not reviewed this mod. The author's own verification is not assumed: ModJolt runs every check again on your machine when you import it.

## What it does and does not do

It changes these files of aws/aws-cli at commit `169cf6f336ae` (from tag `2.44.3`):

- `awscli/botocore/configloader.py`
- `awscli/topics/config-vars.rst`
- `tests/unit/botocore/test_configloader.py`

| Check | What it shows | Command |
|---|---|---|
| `config-d` | proof: failed without the mod, passed with it | `python3 "$MODJOLT_CHECKS/configd.py" configd` |
| `unchanged-without-folder` | guard: passed with and without the mod | `python3 "$MODJOLT_CHECKS/configd.py" stock` |

Flagged by the automatic screen (shown again before you approve):

- names a new network address: main (tests/unit/botocore/test_configloader.py)
- names a new network address: acme (tests/unit/botocore/test_configloader.py)

It does not touch your existing copies of aws-cli or their data: your agent fetches a fresh copy. Undo restores code, not data the app stored while the mod ran. A check proves the behaviour it tests, not that the code is safe.

**Safety.** Someone else's code. Its checks, dependency install and build then run in the operating system's sandbox and with no network (the dependency download alone reaches package hosts, pinned by the lock file, and runs nothing; the rest of the install and builds then run sandboxed without network). The app then runs with your own rights.

## Licence

- Upstream: [aws/aws-cli](https://github.com/aws/aws-cli), Apache-2.0; its licence file: [UPSTREAM-LICENSE.txt](UPSTREAM-LICENSE.txt) (`LICENSE.txt`). The change follows the upstream licence.
- This repository's own files (checks, docs) are MIT ([LICENSE](LICENSE)), unless their creator says otherwise.
- This mod: Amit Spitzer
- Independent of the aws/aws-cli project. Licence notices stay if the credit below is removed.

<!-- modjolt:generated end -->

Made with [ModJolt](https://github.com/modjolt/modjolt). This line may be removed. The licence notice stays.
