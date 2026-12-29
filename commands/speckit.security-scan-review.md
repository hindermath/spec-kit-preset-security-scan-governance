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

## Prüfumfang und Fristen / Scope and expiry

DE: Vor dem Lauf Verfahren, unabhängige Prüfstelle, erlaubte Quellen, Datenarten, Ziele und
Entscheidungsbefugnisse festhalten. Nur mit diesem Auftrag technische Ergebnisse automatisch
auswerten. Übermittlung ersetzt keine Bestätigung. Status bleibt lesend. Bei jedem Aufruf
`--required-component` für jede Pflichtdatei einschließlich Build und Wartung wiederholen.
`--horizon-hours` auf die erwartete Dauer bis zur Übergabe aufrunden.

Vor jedem Feature die gebundene Kette bis zum ersten Vorgänger prüfen. Das früheste
`validUntil` gilt. Bei Warnung die betroffene Quittung über Berichts-ID, Herkunft und Hash
identifizieren, vor Ablauf gezielt erneuern und nachgelagerte Bindungen neu prüfen.
Unveränderte gültige Belege behalten. Nur ein unabhängiges aktuelles `Pass` erlaubt die
technische Übergabe. Die persönliche Abnahme bleibt separat.

EN: Before the run record the method, independent reviewer, allowed sources, data classes,
destinations and decision authority. Process technical results automatically only within
this order. Transfer permission cannot confirm results. Status remains read-only. On every
invocation repeat `--required-component` for each required file including build and
maintenance. Round expected time to handoff up to whole hours for `--horizon-hours`.

Before each feature verify the pinned chain back to the first predecessor. The earliest
`validUntil` governs. On warning identify the affected receipt by report ID, origin and
digest, renew it before expiry and recheck downstream bindings. Retain unchanged valid
evidence. Only a current independent `Pass` permits technical handoff. Personal acceptance
stays separate.
