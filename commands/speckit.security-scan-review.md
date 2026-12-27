---
description: Review after functional tests.
---
# speckit.security-scan-review

Prüfe alle Nachweise nach den Funktionstests. Nur Pass erlaubt Abschluss und abhängige Übergabe. Dokumentiere Restpunkte ohne Rohdaten.

Review after functional tests. Only Pass permits completion and dependent handoff. Summarize remaining work without raw evidence.

DE: Starte im Git-Projektordner. Verwende nur die vom Projekt unabhängig bestätigten externen Pfade und Prüfsummen. Lies `.specify/presets/security-scan-governance/docs/guide.md`. Übergib keine Geheimnisse. Der Befehl erteilt keine Schreib- oder Lieferfreigabe.

EN: Start at the Git root. Use independently approved external paths and pins. Read `.specify/presets/security-scan-governance/docs/guide.md`. Keep secrets out. No write or delivery authority.

PowerShell 7 / Bash

```powershell
pwsh -NoProfile -File .specify/presets/security-scan-governance/scripts/Test-FeatureEvidence.ps1 review @approvedArguments
```

```bash
bash .specify/presets/security-scan-governance/scripts/Test-FeatureEvidence.sh review "${approvedArguments[@]}"
```
