---
description: Read only.
---
# speckit.security-scan-status

Nur lesen. Zeige fehlende Berichte, Werkzeughinweise und Gültigkeit. Erzeuge keine Übergabe.

Read only. Show missing evidence, tool guidance and expiry. Never hand off.

DE: Starte im Git-Projektordner. Verwende nur die vom Projekt unabhängig bestätigten externen Pfade und Prüfsummen. Lies `.specify/presets/security-scan-governance/docs/guide.md`. Übergib keine Geheimnisse. Der Befehl erteilt keine Schreib- oder Lieferfreigabe.

EN: Start at the Git root. Use independently approved external paths and pins. Read `.specify/presets/security-scan-governance/docs/guide.md`. Keep secrets out. No write or delivery authority.

PowerShell 7 / Bash

```powershell
pwsh -NoProfile -File .specify/presets/security-scan-governance/scripts/Test-FeatureEvidence.ps1 status @approvedArguments
```

```bash
bash .specify/presets/security-scan-governance/scripts/Test-FeatureEvidence.sh status "${approvedArguments[@]}"
```
