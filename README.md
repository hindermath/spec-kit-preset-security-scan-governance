# Security Scan Governance

**v0.2.0 · Paket / Package · MIT**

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

## Einsatz und Feldtests / Practical use and field testing

- **Praktischer Einsatz** — Das [frühere Pilotprofil][practice-pilot] enthielt v0.1.0. Das [Pilotprofil für v0.2.0][practice-pilot-current] ist für freigegebene isolierte Tests vorgesehen. Ein öffentlicher Projektlauf ist hier nicht belegt.
- **Feldtest** — [Szenario A][practice-field] (`NotCovered`) auf macOS 27.2 mit C# und .NET SDK 11.0.100 dokumentiert keinen Lauf dieses Presets.
- **Kontinuierliche Verbesserung** — Ein öffentlicher Änderungsnachweis aus einem Feldtest steht aus. Beim Pilotversuch sollten Prüfbericht und Entscheidung am selben Stand verglichen werden.
- **Aussagegrenzen** — Aus der Profildefinition folgt keine erfolgreiche Prüfung eines Features.

- **Practical use** — The [earlier pilot profile][practice-pilot] included v0.1.0. The [pilot profile for v0.2.0][practice-pilot-current] is intended for approved isolated tests. No public project run is evidenced here.
- **Field testing** — [Scenario A][practice-field] (`NotCovered`) on macOS 27.2 with C# and .NET SDK 11.0.100 records no run of this preset.
- **Continuous improvement** — No public field-driven change is documented here. The pilot should compare the report and decision against the same candidate.
- **Evidence boundaries** — The profile definition alone cannot establish that a feature passed.

[practice-pilot]: https://github.com/hindermath/home-baseline/blob/aee99015dae1104203b55abf166aa67f89993fd1/scripts/config/spec-kit-security-scan-governance-presets.json
[practice-field]: https://github.com/hindermath/home-baseline/blob/13e2a2aea8d8a602f99ba8fcbbebb72129aa4f6b/docs/runbooks/preset-e2e/evidence/scenario-a-mac-b-csharp.md#evidence-coverage-limits
[practice-pilot-current]: https://github.com/hindermath/home-baseline/blob/187b6e7752f7877c40f16e4370ad7e04d06e40a0/scripts/config/spec-kit-security-scan-governance-presets.json
