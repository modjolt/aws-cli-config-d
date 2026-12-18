The AWS CLI 2.44.3 with one change: every file in `~/.aws/config.d/` is read as part of `~/.aws/config`. `~/.aws/config` wins when a profile is in both; within the folder the first file by name wins. Without the folder nothing changes.

**Install** (same steps as AWS's own zip). Next to your current AWS CLI, in your home folder:

```bash
unzip aws-cli-config-d-linux-x86_64.zip
./aws/install -i ~/.local/aws-cli-config-d -b ~/.local/bin
~/.local/bin/aws --version
```

Or in place of AWS's install: `sudo ./aws/install --update`. To go back, install AWS's official package again.

Files: Linux x86_64 and aarch64 (built in Amazon Linux 2023, runs there and on newer distributions), macOS Intel (on Apple silicon it runs through Rosetta 2). On a Mac, a zip downloaded in a browser needs `xattr -dr com.apple.quarantine aws` after unzipping.

Built from AWS's source at 2.44.3 and [the patch in this repository](https://github.com/modjolt/aws-cli-config-d/blob/main/config-d/patch.diff) by [a public workflow](https://github.com/modjolt/aws-cli-config-d/blob/main/.github/workflows/release.yml) with AWS's own `portable-exe` source build. Each zip was installed with its own `aws/install` and the mod's checks were run on the installed command: in Amazon Linux 2023, Ubuntu 22.04 and 24.04 (x86_64 and ARM64), and macOS. `gh attestation verify <file> --repo modjolt/aws-cli-config-d` shows where a file was built.

Only the AWS CLI reads the folder; boto3, Terraform and other SDKs still read `~/.aws/config` alone.

Not made or endorsed by Amazon Web Services. The AWS CLI is Apache-2.0.
