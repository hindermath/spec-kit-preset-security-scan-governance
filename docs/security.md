# Bedrohungsmodell und Grenzen / Threat model and limits

## Deutsch

**Vertrauen.** Nur in einer isolierten, stabilen Arbeitskopie mit
vertrauenswürdigem Git, lokaler Konfiguration und freigegebenem Prüfkern
arbeiten. Die CI muss Projektidentität, erwartete Serie, Commit und die Pins
unabhängig vom PR liefern. Die prüfende Stelle bestätigt die vollzähligen
Berichte einschließlich offener Altbefunde. Eine Prüfsumme belegt die
Übereinstimmung von Bytes. Die Autorisierung und die menschliche
Risikoentscheidung prüft die Stelle, die die Quittung ausstellt. Das Preset
liest keine Konten. Es veröffentlicht keine Rohdaten. Auch das Ergebnis
kann interne Kennungen enthalten und bleibt privat.

**Umfang.** Git-Wurzel, Basis, Arbeitsdateien einschließlich nicht ignorierter
Neuzugänge, Löschungen und Dateimodi. Ignorierte Dateien liegen außerhalb.
Prüfrelevante Konfiguration deshalb versionieren oder als Regeländerung binden.
Keine Links, Unterprojekte, Teil-Checkouts oder unaufgelösten Konflikte.
PR-Prüfung verlangt die unveränderten Blob-Bytes. Bei Zeilenumwandlung
oder Filtern eine unveränderte Arbeitskopie bereitstellen. Auf Windows
gilt im PR der Git-Modus. Kein paralleler Schreibzugriff während der Prüfung.
Maximal 8 MiB je externem Beleg. Für große Berichte vorab vertrauenswürdig
normalisieren. Zeitangaben als ISO 8601 mit Sekunden und Zeitzone.

**Entscheidung.** Critical, High und Medium sperren immer. Low braucht
Korrektur oder belegte menschliche Zustimmung mit verantwortlicher Person,
Grund, betroffenem Feature, erneuter Prüfanlass und Ablaufzeit.
Informational bleibt sichtbar. Ein anderer grüner Bericht überschreibt
keinen Befund. Unbekannte Herkunft oder Schwere sperrt.

**Optionales Zusatzprofil.** Nur nach lokaler Freigabe in der externen
Richtlinie `additional` auf `daybreak` setzen. Lokal gilt `local-only`.
Ab erstem freigegebenem Push kann die autorisierte Projektstelle die
Standard-Prüfung dem genauen PR-Commit zuordnen. Kein Cloud-Auftrag durch
Installation oder Push. Der Adapter übergibt die Versuche geordnet als
`additional` mit Werkzeug `daybreak`. Vollständige Ergebnisse und
Befunde verlangen `observedHead`. Bei `running` oder `unknown` warten und
denselben Auftrag prüfen. Nur bestätigte technische Fehler (`failure`)
erlauben zwei Wiederholungen. Nach drei Fehlern, bei `logout` oder
`denied` genügt die allgemeine Prüfung mit Hinweis. Bekannte Befunde bleiben
verbindlich. Keine automatische Rechteänderung.

**Nachweise.** NIST SSDF und CWE Top 25 dienen der Entwicklungsprüfung.
Die Tests prüfen Vertrauensgrenzen, ungültige Daten und Zustandswechsel.
Das lokale Prüfwerkzeug hat keinen HTTP-Dienst und keine KI-Laufzeit.
ASVS, AI-SBOM, Zero Trust für verteilte Dienste und Cloud-Betriebsnachweise
C3A/C5 sind dafür N/A. Externe Anbieter werden vom nutzenden Projekt bewertet.
DS-GVO, NIS2, CRA, EU AI Act und DORA bleiben für konkrete Nutzung und
Auslieferung offen. Für die spätere Veröffentlichung sind Tag, ZIP,
SHA-256, Dateiliste, SBOM, Provenance nach SLSA und ggf. VEX separat zu prüfen.
Vor dem ersten Release die Schutzregeln und die CI-Quelle erneut prüfen.

## English

Use a trusted validator and Git configuration in a stable isolated checkout.
An independent issuer verifies repository identity, chain, commit, authorization,
complete sources, unresolved findings and human acceptance. Supply its pins
outside PR control. Digests bind bytes. They do not authenticate the issuer.
Keep reports and decisions private. The host must enforce a required check.

Scope covers the repository, base, nonignored new files, deletions and modes.
Bind relevant ignored configuration in the rules or track it. Use a full
conflict-free checkout without links, submodules or concurrent writers.
PR bytes must match Git blobs. Windows PR mode comes from Git. External
files are limited to 8 MiB each. Use timestamps with seconds and timezone.

Critical, High and Medium block. Low requires correction or a human owner,
rationale, feature scope, recheck trigger and expiry. Informational is recorded.
Conflicting sources retain open findings. Unknown origins or severity block.

The opt-in Daybreak profile evaluates ordered, authorized Standard job receipts
only after push. Local status stays local-only. Require observedHead for
completed results and findings. Reconcile running or unknown jobs first.
Allow two retries after confirmed technical failure. After three failures,
expired login or denied access, record the warning and rely on mandatory
generic evidence. Known findings still apply. No automatic cloud jobs or grants.

NIST SSDF and CWE Top 25 guide development. Local CLI only, no web service,
distributed runtime or shipped AI. ASVS, AI-SBOM and operational cloud controls
are N/A for this tool. Review external providers and regulatory scope for each
deployment. Verify tag, ZIP, hashes, inventory, SBOM, SLSA provenance, VEX
where applicable, protections and trusted CI separately before release.
