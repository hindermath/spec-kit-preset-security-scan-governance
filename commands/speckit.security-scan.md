---
description: Prepare the subject and required checks for the approved local or CI evidence provider.
---
# speckit.security-scan

Ermittle die Pflichtnachweise und den Prüfstand. Übergib den Auftrag an die zugelassene lokale oder CI-Berichtsstelle. Ohne deren Berichte bleibt die Prüfung offen.

Prepare the subject and required checks for the approved local or CI evidence provider. Await its receipts.

DE: Starte im Git-Projektordner. Verwende nur die vom Projekt unabhängig bestätigten externen Pfade und Prüfsummen. Lies `.specify/presets/security-scan-governance/docs/guide.md`. Übergib keine Geheimnisse. Der Befehl erteilt keine Schreib- oder Lieferfreigabe.

EN: Start at the Git root. Use independently approved external paths and pins. Read `.specify/presets/security-scan-governance/docs/guide.md`. Keep secrets out. No write or delivery authority.

PowerShell 7 / Bash

```powershell
pwsh -NoProfile -File .specify/presets/security-scan-governance/scripts/Test-FeatureEvidence.ps1 request @approvedArguments
```

```bash
bash .specify/presets/security-scan-governance/scripts/Test-FeatureEvidence.sh request "${approvedArguments[@]}"
```
