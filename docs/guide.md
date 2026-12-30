# Bedienung und Rückkehr

Start im Git-Wurzelordner eines **isolierten**, bereits mit Codex-Skills initialisierten
Testprojekts mit mindestens einem Commit. Benötigt werden Git, Spec Kit 0.12.11,
Python ab 3.11 und PowerShell 7 oder Bash. Die folgenden Beispiele nutzen die lokale Entwicklungsvariante. Wenn du bereits das [Archiv](../README.md#preset-start) installiert hast, überspringe die Zeile mit `add --dev`. Die lokale Quelle liegt im
Nachbarordner `spec-kit-preset-security-scan-governance`. Vorher die vorhandenen
generierten Skills und die Registry außerhalb des Projekts sichern und prüfen.
Bei eigenen Änderungen nur in einer frischen Testkopie fortfahren.

Das folgende Beispiel nutzt eine freigegebene Richtlinie im Nachbarordner
`evidence`. Der Projektverantwortliche liefert die Prüfsumme über einen
unabhängigen Kanal, hier als Umgebungsvariable `POLICY_SHA256`. Ein Pfad
oder ein selbst berechneter Hash aus einem fremden PR ist keine Freigabe.
Die Beispiel-IDs durch echte Kennungen ersetzen. In beiden Shells aus
demselben Projektordner arbeiten. Nur eine Variante ausführen.

## PowerShell 7

```powershell
Get-Location
specify preset add --dev ../spec-kit-preset-security-scan-governance --priority 16
specify preset info security-scan-governance
$dir = (Resolve-Path ../evidence).Path
$gate = '.specify/presets/security-scan-governance/scripts/Test-FeatureEvidence.ps1'
$opts = @('--policy', (Join-Path $dir 'policy.json'), '--policy-sha256', $env:POLICY_SHA256,
          '--series', 's1', '--feature', 'calc', '--run', 'r1', '--mode', 'local')
& $gate status @opts
& $gate request @opts
# Erst mit bestätigtem Beleg / Only with approved receipt
& $gate review @opts --receipt (Join-Path $dir 'receipt.json') --receipt-sha256 $env:RECEIPT_SHA256
```

## Bash

```bash
pwd
specify preset add --dev ../spec-kit-preset-security-scan-governance --priority 16
specify preset info security-scan-governance
dir=$(cd ../evidence && pwd -P)
gate=.specify/presets/security-scan-governance/scripts/Test-FeatureEvidence.sh
opts=(--policy "$dir/policy.json" --policy-sha256 "$POLICY_SHA256"
      --series s1 --feature calc --run r1 --mode local)
bash "$gate" status "${opts[@]}"
bash "$gate" request "${opts[@]}"
# Erst mit bestätigtem Beleg / Only with approved receipt
bash "$gate" review "${opts[@]}" --receipt "$dir/receipt.json" --receipt-sha256 "$RECEIPT_SHA256"
```

## Auswertung

- `info` zeigt 0.2.0. Ohne Beleg melden Status und Auftrag `Blocked`
  (Exit 1) und nennen Pflichtwerkzeuge samt Plattformhinweis. Eine fehlende
  Rückmeldung bedeutet fehlenden Nachweis. Die Verfügbarkeit des Werkzeugs
  im CI-System muss der Betreiber bestätigen. Es gibt keine automatische Installation.
- Der Auftrag gibt `subject` aus. Die vertrauenswürdige Projektstelle prüft die
  Ausführung aller erforderlichen Werkzeuge und des KI-Reviews, bindet sie an
  genau diesen Stand und bestätigt die vollständige [Quittung](../schemas/receipt.schema.json)
  samt externem SHA-256. Einzelberichte heißen `<id>.json` im selben externen
  Ordner und entsprechen [JSON](../schemas/findings.schema.json) oder dem unten
  beschriebenen SARIF-Ausschnitt. Das [Regelwerk](../schemas/policy.schema.json)
  benennt Werkzeug, akzeptierte Herkunft, Regelversion, Frist und Hilfen.
  Das [Beispiel](../templates/dotnet.json) ist eine Vorlage. Nur tatsächlich
  genutzte, kostenfreie und projektseitig geprüfte Quellen freigeben.
- Exit 0 mit `Pass` im [Ergebnis](../schemas/result.schema.json) von `review`
  erlaubt die Übergabe. `Pending` wartet auf die laufende Prüfung.
  `NeedsRevalidation` verlangt aktuelle Belege. Bei `Blocked` Ursachen
  beheben und erneut prüfen. Fehlerhafte CLI-Argumente liefern Exit 2.
  Nur bereinigte Zusammenfassungen veröffentlichen.
- Für einen PR `--mode local` durch `--mode pr --head <vollständige-Commit-ID>`
  ersetzen. Die ID kommt vom vertrauenswürdigen Lieferprozess. Bei Übergang
  den ursprünglichen Basis-Commit mit `--base` beibehalten. Die Projektstelle
  darf bei identischem Umfang, Inhalt, Feature, Lauf und Regeln den lokalen
  `subject` als `reusedSubject` im neuen, für den PR autorisierten Beleg
  bestätigen. Gemeinsame Stände neuer Serien erneut prüfen. Jede PR-Prüfung
  bleibt verbindlich.
- Vor der nächsten abhängigen Arbeit die unveränderliche vorherige
  `review`-Ausgabe über `--handoff`, `--handoff-sha256` und `--predecessor`
  (Feature-ID) binden. Die Seriensteuerung muss die erwartete Kette und
  die Identität des Produzenten unabhängig prüfen. Bei Ablauf die Kette
  aktualisieren. Unabhängige Serien brauchen eigene Kennungen.
- Rückweg im isolierten Git-Wurzelordner für beide Shells über
  `specify preset remove security-scan-governance`. Bei Spec Kit 0.12.11
  kann `.agents/skills/speckit-implement/SKILL.md` fehlen. Auch vorhandene Dateien können sich geändert haben.
  Vergleiche alle Befehle und die Registry byteweise mit der Sicherung.
  Halte bei Unterschieden an. Stelle den vollständigen geprüften Ausgangsstand
  in der isolierten Kopie wieder her und prüfe Dateien und Preset-Liste erneut.

## English

Start at the Git root of a disposable initialized Codex skills project with
one commit, Git, Spec Kit 0.12.11, Python 3.11+ and PowerShell 7 or Bash.
Keep verified snapshots of existing skills and registry outside the checkout.
Run one example above. Skip the `add --dev` line if you installed the [archive](../README.md#preset-start). The sibling folders contain the trusted source and
external evidence. Supply independently confirmed pins as environment
variables. Use real series, feature and run IDs. Do not trust PR-supplied pins.

Expect 0.2.0 from info. Status and request without proof return Blocked (1)
with platform guidance. Check tool availability with the operator. Nothing
is installed automatically. The approved issuer verifies execution, scope,
origins, mandatory tools and AI review, then binds the exact request subject
to a complete receipt. Each report is a sibling file named by its ID plus
`.json`. Use the linked schemas above. The .NET example requires project
review of each free source. Only Pass (0) from review permits handoff.
Pending waits. Renew expired or changed evidence for NeedsRevalidation.
Resolve Blocked before retrying. Invalid CLI arguments return 2.

For PRs select `--mode pr --head <full-commit>` from the trusted delivery
controller. Preserve the original `--base`. Only a freshly approved PR receipt
may attest unchanged local evidence using `reusedSubject`. Reassess combined
work and keep all required PR checks. Supply the immutable prior review via
`--handoff`, `--handoff-sha256` and `--predecessor` for dependent work.
Verify the expected producer and chain independently. Remove the preset
with the command above. Removal can leave missing or changed files. Compare all commands and the registry byte for byte with the backup. Stop on any difference. Restore the complete verified baseline in the isolated copy and recheck all files and the preset list.

## SARIF 2.1.0

DE: Genau ein Lauf mit passendem `tool.driver.name` und `version`,
mindestens einem erfolgreichen Aufruf und ausschließlich erfolgreichen
`invocations[].executionSuccessful`. Jedes `results[]` braucht `ruleId`
und eindeutiges `properties.severity`. Für genehmigte Low-Entscheidungen
das geprüfte JSON-Format mit `acceptance` verwenden. Eine leere Ergebnisliste
zählt nur mit bestätigter Ausführung und vollständiger Abdeckung.

EN: Supply exactly one run with matching driver name and version, at least
one invocation and all executions successful. Each result requires ruleId
and explicit properties.severity. Use the reviewed JSON format for accepted
Low decisions. Empty results require attested completion and full coverage.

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
