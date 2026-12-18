# AWS CLI, with a ~/.aws/config.d/ folder

<!-- modjolt:generated start -->
<img src="images/modjolt-mark.png" alt="ModJolt" width="160">

**Official [ModJolt](https://github.com/modjolt/modjolt) mod.** ModJolt: you describe the feature you want in an app, Claude Code builds it, and ModJolt keeps it working when the app updates. Not endorsed by Amazon Web Services.

![A terminal: ~/.aws/config.d holds two files, acme and initech; aws configure list-profiles shows their profiles next to default, and aws configure get reads their settings](images/config-d.png)

Keep your AWS profiles in separate files: one per organization, team or client in `~/.aws/config.d/`, and the AWS CLI reads them all as if they were in `~/.aws/config`. Add a client by dropping in a file, remove one by deleting it, and hand a teammate or a container just the file they need. For the [AWS CLI](https://github.com/aws/aws-cli) **2.44.3**.

[Asked for since March 2022](https://github.com/aws/aws-cli/issues/9036) (277 thumbs-up). People in the thread juggle a few thousand accounts or three companies' setups in one long file, and edit it with sed.

**Get it.** On Linux x64, installed next to the AWS CLI you have:

```bash
curl -fsSLO https://github.com/modjolt/aws-cli-config-d/releases/download/v1/aws-cli-config-d-linux-x86_64.zip
unzip -q aws-cli-config-d-linux-x86_64.zip && ./aws/install -i ~/.local/aws-cli-config-d -b ~/.local/bin
```

Then `~/.local/bin/aws --version` says `aws-cli/2.44.3`. [All downloads](https://github.com/modjolt/aws-cli-config-d/releases/latest): Linux (x86_64 and aarch64) and macOS (Intel; on Apple silicon it runs through Rosetta 2).

**Asked for in** [aws-cli #9036](https://github.com/aws/aws-cli/issues/9036) ([our answer](https://github.com/aws/aws-cli/issues/9036#issuecomment-7837781229)).

## Install

**Runs on macOS.** Not tried on Linux yet.

**1.** Once, in Claude Code:

```text
/plugin install modjolt --marketplace modjolt/modjolt
```

**2.** Paste:

```text
Give me aws/aws-cli with this exact mod: https://github.com/modjolt/aws-cli-config-d/tree/68beabaeccb9a29e2e9c88d2ad058e0675263493/config-d and nothing else. Use ModJolt from its Claude Code plugin; if ModJolt is not installed, stop and ask me to run /plugin install modjolt --marketplace modjolt/modjolt first. Use a fresh copy of the AWS CLI version the mod names. Show me what the mod changes and stop for my own approval before any third-party code runs. Then open the working app.
```

Nothing from the mod runs until you approve it in your own terminal. The link is pinned to commit `68beabaeccb9a29e2e9c88d2ad058e0675263493`.

## What it does and does not do

Every file in `~/.aws/config.d/` is read as part of `~/.aws/config`, in name order. If `AWS_CONFIG_FILE` points elsewhere, the folder is that file's name plus `.d`.

- **Everything a config file can hold**: profiles, `[sso-session]` and `[services]` sections, roles, and keys. An SSO profile can use a session defined in another file.
- **`~/.aws/config` wins** when the same profile or section is in both. Within the folder the first file by name wins. Sections are not combined.
- **Skipped**: hidden files, names ending in `~` (editor backups) and subfolders.
- **Without the folder nothing changes.** `aws configure set` still writes to `~/.aws/config`.

**Good to know.**

- Only the AWS CLI reads the folder. boto3, Terraform and the other SDKs still read `~/.aws/config` alone. If you need every tool to see the profiles, [aws-config-d](https://github.com/awesome-foundation/aws-config-d) and [Granted](https://github.com/common-fate/granted) profile registries build one combined file.
- `~/.aws/credentials` has no `.d` folder; keys can go in a `config.d` file instead.

**Tests.** The checks run the real `aws` command in a temporary home folder with made-up profiles and no network: `aws configure list-profiles` and `aws configure get` read the files, `~/.aws/config` wins, the first file wins, hidden and backup files are skipped, keys in a folder file come out of `aws configure export-credentials`, an SSO profile finds its session in another file, `AWS_CONFIG_FILE` moves the folder, and it works without `~/.aws/config`. A second check makes sure that without the folder nothing changes and that `aws configure set` writes only to `~/.aws/config`. The AWS CLI's own unit tests pass (5,067), with 7 new ones for the folder, and the CLI's built-in help (`aws help config-vars`) describes it.

**Create.** Ask Claude to extend this mod and keep these checks. That stays on your machine until you share it.

**Share.** A mod you publish is a community mod under your name. It is not an official ModJolt mod.

## Checks and the tested code

| | Application runtime | Check record |
|---|---|---|
| macOS | Native. | 2026-12-18, on a Mac. Code: AWS CLI 2.44.3, mod tree `68beabaeccb9a29e2e9c88d2ad058e0675263493`. Evidence: `config-d/images/config-d.png` in that tree. Checks: `config-d` and `unchanged-without-folder`. |
| Linux | The app can run on Linux. | Not recorded. |

No Node.js requirement. Python 3.9 or newer. The download at the top needs neither Python nor ModJolt.

## Licence

Independent mod, not endorsed by Amazon Web Services; the code change follows AWS CLI's Apache-2.0 licence ([UPSTREAM-LICENSE](config-d/UPSTREAM-LICENSE)); this repository's own files (checks, docs) are MIT ([LICENSE](LICENSE)).

Made with [ModJolt](https://github.com/modjolt/modjolt). Make the feature. Keep the change. Share the feature, not the fork.
<!-- modjolt:generated end -->
