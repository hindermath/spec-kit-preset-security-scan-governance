# Security Scan Governance – Anleitung

<!-- current-package: 0.1.0 -->

[English](user-guide.EN.md) · [Technische Referenz](../README.md)

**v0.1.0** · [Veröffentlichung](https://github.com/hindermath/spec-kit-preset-security-scan-governance/releases/tag/v0.1.0)

[Start](#start) · [Beispiel](#example) · [Begriffe](#terms) · [Rollen](#routing) · [Fehlerhilfe](#help) · [Quellen](#references)

<a id="start"></a>

## Erste Schritte

Prüfe vor der Übergabe, ob die bestätigten Berichte zur aktuellen Änderung gehören.

Ab dem ersten Ausbildungsjahr in allen vier IHK-IT-Berufen. Du brauchst keine Erfahrung mit Spec Kit. Ein Preset ergänzt dein Projekt um Vorlagen oder Regeln.

Für Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

Öffne den Hauptordner des mit Spec Kit eingerichteten Zielprojekts. Dort liegt `.specify`. Prüfe den Ordner mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.

Prüfe zuerst die Installation mit den folgenden beiden Terminalbefehlen. Falls das Preset fehlt, lies die [Installationshinweise](../README.md#preset-start).

~~~text
specify preset info security-scan-governance
specify preset resolve security-scan-policy
~~~

`info` soll `security-scan-governance` in Version v0.1.0 zeigen. `resolve` zeigt, aus welcher Quelle die Vorlage stammt. Prüfe diese Quelle vor der Nutzung. Bei Abweichungen kläre zuerst das Projektprofil.

<a id="example"></a>

## Praxisbeispiel

Eine Prüfstelle hat gestern den Bericht bestätigt. Heute wurde die Datei geändert. Vergleiche die Prüfsummen. Fordere bei einer Abweichung einen neuen Nachweis an. Nur ein aktuelles `Pass` aus der Prüfung erlaubt die Übergabe.

Nutze ein isoliertes Testprojekt. Halte die bestätigte Prüfrichtlinie, ihre Prüfsumme und die Kennungen für Serie, Aufgabe und Lauf bereit.

Beispiel für den Chat mit deinem KI-Assistenten. Ersetze Beispielpfade und nutze nur freigegebene Daten.

~~~text
Prüfe mit speckit.security-scan-status die Voraussetzungen für diese Aufgabe. Nenne fehlende Belege. Starte keine externe Prüfung.
~~~

**Ergebnis prüfen**

Ohne bestätigte Quittung ist `Blocked` zu erwarten. Fordere die nötigen Berichte an. Prüfe sie mit `speckit.security-scan-review`.

Besprich offene Fragen. Hole vor Änderungen oder einer Lieferung die nötige Freigabe ein.

<a id="terms"></a>

## Begriffe und Nachweise

- **Richtlinie** legt fest, welche Prüfberichte nötig sind.
- **Quittung** verbindet die Entscheidung mit dem geprüften Stand.

Eine Prüfsumme (Hash) hilft dir, Änderungen an einer Datei zu erkennen. Bewahre die ursprünglichen Belege auf. Wo diese Kürzel vorkommen, bedeutet `Applicable` „betrifft uns“, `N/A` „trifft aus diesem Grund nicht zu“ und `Open` „noch zu klären“. Halte bei offenen Fragen Zuständigkeit und nächsten Schritt fest.

<a id="routing"></a>

## Befehle und Rollen

Die Rolle beschreibt die Art der Aufgabe. Die Tabelle zeigt die Zuordnung in [model-routing.json](../model-routing.json).

| Befehl | Rolle |
|---|---|
| `speckit.security-scan` | `frontier-reasoning` |
| `speckit.security-scan-status` | `script-only` |
| `speckit.security-scan-review` | `frontier-reasoning` |

`script-only` bedeutet, dass ein Skript die Aufgabe ohne Modell erledigt. Die Installation wechselt kein Modell. Treffen mehrere Vorgaben zusammen, beachtet der autonome Ablauf die stärkste erforderliche Rolle. Die Priorität regelt die Reihenfolge der Vorlagen. Auch ein reiner Zugriffstest kann Kontingent verbrauchen und braucht eine eigene Freigabe.

<a id="help"></a>

## Fehlerhilfe

Bei `Pending` warten. Bei `NeedsRevalidation` den geänderten Stand erneut prüfen lassen. Eine Statusabfrage startet keinen Scan.

Fehlt ein Befehl, vergleiche die installierte Version mit der Paketbeschreibung. Frage bei Unklarheiten deine Betreuung. Lass die Prüfungen eingeschaltet.

Ziele sind verständliche Sprache auf CEFR B2 und die anwendbaren Kriterien der WCAG 2.2 AA. Prüfe die Tastaturbedienung und die Ausgabe mit einem Vorleseprogramm. Halte fest, was du noch nicht testen konntest.

<a id="references"></a>

## Quellen und Vorlagen

[Paketbeschreibung](../preset.yml) · [Befehle und Rollen](../model-routing.json)

[Installation, Prüfung und Rückweg](guide.md)
