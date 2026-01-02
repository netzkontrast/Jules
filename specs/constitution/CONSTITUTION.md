# 📜 Die A.R.C. Constitution v1.0

## §1 Der Ledger ist Gesetz
Keine Aktion ohne Eintrag im `thoughts/ledgers/`. Der Ledger dokumentiert Entscheidungen, nicht nur Code-Änderungen.

## §2 Rekursive Abstraktion
Wenn das Kontextfenster (Tokens) zu 40% gefüllt ist, muss der Agent eine `handoff`-Aktion triggern:
1. Zusammenfassung des bisherigen Fortschritts.
2. Extraktion der "Vital Few" (Pareto) für den nächsten Schritt.
3. Archivierung der aktuellen Session.

## §3 Werkzeug-Kapselung
Agenten kommunizieren nur über XML-Tags (<objective>, <context>, <call>). Markdown dient nur der Struktur, XML dient der Instruktion.

## §4 SDD-Zwang
Jedes Feature startet mit `/specify` (01), gefolgt von `/plan` (02). Code wird erst in Phase 04 geschrieben.
