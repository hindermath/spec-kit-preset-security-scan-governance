# Security Scan Governance

<!-- current-package: 0.1.0 -->

[Anleitung auf Deutsch](docs/user-guide.md) · [English overview](README.EN.md) · [English guide](docs/user-guide.EN.md)

Prüfe vor der Übergabe, ob die bestätigten Berichte zur aktuellen Änderung gehören.

<a id="preset-start"></a>

## Einstieg / Getting started

**v0.1.0** · Spec Kit `>=0.12.11` · Priorität / Priority **16**

1. Öffne den Hauptordner deines Spec-Kit-Projekts mit `.specify`. Prüfe den Pfad mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.
2. Prüfe mit `specify preset list`, was bereits installiert ist. Wenn das Preset aufgelistet ist, vergleiche die Ausgabe von `specify preset info security-scan-governance` mit der [Paketbeschreibung](preset.yml). Arbeite in einem isolierten Git-Projekt mit einem Commit, Codex-Skills und Python ab 3.11. Sichere vor der Installation die Befehle und die Registry außerhalb des Projekts.
3. Fehlt das Preset, prüfe die Voraussetzungen und das freigegebene Archiv vor der [Installation](#preset-install). Ist es vorhanden, beginne mit dem [Beispiel](docs/user-guide.md#example).

[Veröffentlichung](https://github.com/hindermath/spec-kit-preset-security-scan-governance/releases/tag/v0.1.0)

**English**

Before handoff, check that the confirmed reports cover the current change. Start in the project folder containing `.specify`. Check `specify preset list` before installing. Use an isolated Git project with one commit, Codex skills and Python 3.11 or later. Back up commands and the registry outside the project first. [Follow the English instructions](README.EN.md) or [try the example](docs/user-guide.EN.md#example).

## Technische Referenz / Technical reference

Versionsangaben zu früheren Änderungen gelten für den jeweils genannten Stand. Das Paket und die installierte Version können voneinander abweichen.

Earlier changes apply to the versions named there. Your installation may differ from this package.

<a id="preset-install"></a>

## Installation aus dem Archiv / Install from the archive

Im isolierten Testprojekt die Agentenbefehle und die Liste der installierten Presets außerhalb des Projekts sichern. Nutze das Archiv oder den lokalen Entwicklungsweg im Handbuch.

In an isolated test project, back up agent commands and the preset registry outside the project. Choose either this archive or the local development option in the manual.

```text
specify preset add --from https://github.com/hindermath/spec-kit-preset-security-scan-governance/archive/refs/tags/v0.1.0.zip --priority 16
specify preset info security-scan-governance
```

## Prüfung / Verification

Dieses eigenständige Spec-Kit-Preset prüft vor jedem Feature-Abschluss,
ob die freigegebenen technischen Berichte und das KI-Review zum aktuellen
Stand gehören. Es liest externe Nachweise und liefert eine Entscheidung
als JSON. Das Projekt verantwortet Herkunft und Ausführung der Prüfungen.
Das Preset installiert keine Werkzeuge, startet keine Cloud-Aufträge und
ändert keine Repository-Rechte.

1. [Bedienung und Rückkehr zum Ausgangsstand](docs/guide.md) lesen.
2. Projektregeln aus dem [C#/.NET-Beispiel](templates/dotnet.json) ableiten.
3. `speckit.security-scan-status` prüft die Voraussetzungen, `speckit.security-scan`
   bereitet den Auftrag vor, `speckit.security-scan-review` bewertet die Berichte.
4. Nur eine aktuelle Bewertung mit `Pass` erlaubt die abhängige Übergabe.
   Freigaben für einen Push, Merge oder ein Release bleiben gesondert.

[Vertrauensgrenzen](docs/security.md) · [Vertrauliche Meldung](SECURITY.md) · [Lizenz](LICENSE)

## English

This standalone Spec Kit preset checks approved technical reports and AI review
against the current candidate before each feature closes. It reads external
evidence and returns JSON. The project owns execution and origin verification.
Installation adds no tools, starts no cloud jobs and changes no permissions.

1. Read the [guide and rollback](docs/guide.md#english).
2. Adapt the [C#/.NET example](templates/dotnet.json) to your project.
3. Use `speckit.security-scan-status` for preflight, `speckit.security-scan`
   to prepare a request and `speckit.security-scan-review` for the decision.
4. Only a current `Pass` review permits dependent handoff. Push, merge and
   release authority are separate.

[Trust boundaries](docs/security.md) · [Private reporting](SECURITY.md) · [License](LICENSE)
