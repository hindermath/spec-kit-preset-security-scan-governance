# Security Scan Governance

**v0.1.0 · Entwicklung / Development · MIT**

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
