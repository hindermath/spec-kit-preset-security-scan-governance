DE: Vor der Implementierung `speckit.security-scan-status` aufrufen. Als Pflichtprüfung `security-scan-governance` mit dem Befehl `Test-FeatureEvidence` und `review` für jedes Feature festlegen. Projektregeln, vertrauenswürdige Berichtsquellen, Basis und Werkzeugverfügbarkeit vorab klären.

EN: Before implementation run `speckit.security-scan-status`. Declare the mandatory `security-scan-governance` gate with command tokens `Test-FeatureEvidence` and `review` for every feature. Confirm policy, trusted sources, base and tool availability up front.

{CORE_TEMPLATE}

DE: Verbindlich nach Funktionstests und vor jedem Abschluss, auch lokal, `speckit.security-scan` und `speckit.security-scan-review` anwenden. Nur ein aktuelles `Pass` erlaubt Abschluss. Bei anderen Ergebnissen einen Zwischenbericht ausgeben. Nach Korrekturen erneut prüfen. Kein Admin-Bypass. Beim PR den gemeinsamen Stand und alle Pflichtchecks prüfen.

EN: After functional tests and before every completion, including local work, use `speckit.security-scan` and `speckit.security-scan-review`. Only a current `Pass` permits completion. Otherwise issue an interim report. Recheck after changes. No admin bypass. Verify the combined PR head and all required checks.
