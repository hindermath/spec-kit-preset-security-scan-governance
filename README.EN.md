# Security Scan Governance

[Deutsch](README.md) · [User guide](docs/user-guide.EN.md) · [Technical reference](README.md#technische-referenz--technical-reference)

Before handoff, check that the confirmed reports cover the current change.

## Before you start

Use a project already set up with Spec Kit `>=0.12.11`. Open the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Run `specify preset list`. If the preset is present, check its version with `specify preset info security-scan-governance`. This guide covers **v0.1.0**. If your project uses a different version, check with your team before updating.

Use an isolated Git project with one commit, Codex skills and Python 3.11 or later. Back up commands and the registry outside the project first.

## Installation

If the preset is missing, check the [installation instructions and alternatives](README.md#preset-install), the [requirements](preset.yml), the project rules and the approved archive first. Use the following command once, with permission, in PowerShell 7 or Bash. Priority 16 controls how Spec Kit combines templates.

```text
specify preset add --from https://github.com/hindermath/spec-kit-preset-security-scan-governance/archive/refs/tags/v0.1.0.zip --priority 16
```

[Verify the installed version and template](docs/user-guide.EN.md#start). If the selected source differs from the one you expect, [check the installation](docs/user-guide.EN.md#help) before continuing.

## Example

A reviewer confirmed the report yesterday. A file changed today. Compare the checksums. Request fresh evidence if they differ. Only a current review result of `Pass` permits handoff.

[Try the worked example](docs/user-guide.EN.md#example) · [Check commands and roles](docs/user-guide.EN.md#routing)

[Release](https://github.com/hindermath/spec-kit-preset-security-scan-governance/releases/tag/v0.1.0)
