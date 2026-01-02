hDieses Konzept transformiert das bestehende Repository von einem statischen Framework in ein dynamisches **Agentic Operating System**. Wir nutzen die bewährten Muster des [Gemini-cli-Jules-starter](https://github.com/netzkontrast/Gemini-cli-Jules-starter/tree/main) Repositories und unterziehen sie einer radikalen Refaktorisierung unter dem Paradigma der **rekursiven Abstraktion**.

---

## Teil 1: Intensive Code-Analyse & Eignungsprüfung

Hier bewerten wir die Bestandteile des Original-Codes auf ihre Integration in das neue **A.R.C. (Agentic Recursive Context)** Konzept.

### 1. Die Agenten-Registry (`agents/`)

* **Analyse:** Die Trennung in Spezialisten (Backend, Frontend, Tester) ist exzellent. Das YAML-Frontmatter erlaubt eine saubere Kapselung von Modellen und Farben.
* **Eignung:** **Sehr hoch.**
* **Refactoring-Bedarf:** Die Beschreibungen in den MD-Files sind teilweise zu narrativ. Im neuen Konzept werden diese in **XML-Blöcke** (`<objective>`, `<constraints>`, `<tools>`) überführt, um die Instruction-Following-Präzision zu erhöhen.

### 2. Der SDD-Workflow (`src/context_flow/commands/sdd/`)

* **Analyse:** Die 5 Stufen (Setup, Specify, Plan, Tasks, Implement, Document) sind das Rückgrat der methodischen Entwicklung.
* **Eignung:** **Kritisch/Zentral.**
* **Refactoring-Bedarf:** Die Abhängigkeit von manuellen Befehlen ist zu hoch. Das neue Konzept sieht eine **State-Machine** vor, bei der die Engine erkennt, wenn eine Phase (z.B. `Specify`) durch einen Agenten-Output validiert wurde, um die nächste Phase vorzubereiten.

### 3. Die Context Engine (`context_engine.py` / `engine.py`)

* **Analyse:** Aktuell ein einfacher String-Builder, der Dateien zusammenfügt.
* **Eignung:** **Mittel (Logik muss neu geschrieben werden).**
* **Refactoring-Bedarf:** Die neue Engine muss **Token-bewusst** handeln. Sie darf nicht nur Text mergen, sondern muss bei Erreichen von Schwellenwerten (40% Kontext-Füllung) automatisch das „Folding“ (Handoff) einleiten.

### 4. Das Origami-Protokoll & Handoffs (`docs/INTEGRATION_STRATEGY.md`)

* **Analyse:** Das Konzept der „Faltung“ von Informationen ist theoretisch vorhanden, aber im Code kaum implementiert.
* **Eignung:** **Maximal.** Es wird das Kern-Feature des neuen Projekts.

---

## Teil 2: Finales Konzept für „Project A.R.C.“

Das Ziel ist ein System, das sich selbst verwaltet. Wenn Jules eine Aufgabe stellt, „denkt“ das System in rekursiven Schleifen.

### 1. Architektur: Die Drei Ebenen

1. **Governance Layer (`CONSTITUTION.md`):** Definiert die kognitiven Grenzen (z.B. „Kein Code ohne Test-Spezifikation“).
2. **Execution Layer (The Engine):** Ein Python-Core, der Markdown-Dateien als „Programme“ liest.
3. **Memory Layer (The Ledger):** Ein JSON/YAML-basiertes Gedächtnis, das den State aller Agenten synchronisiert.

### 2. Das Prinzip der rekursiven Abstraktion

Anstatt eine riesige Aufgabe linear abzuarbeiten, nutzt das System einen **Loop**:

1. **Decompose:** Der Navigator bricht Aufgabe X in 3 Teilaufgaben.
2. **Execute:** Ein Sub-Agent bearbeitet Teilaufgabe 1.
3. **Summarize & Fold:** Das Ergebnis von Teilaufgabe 1 wird zu einem kompakten „Fact-Token“ reduziert und in den Ledger geschrieben. Der ursprüngliche, detaillierte Kontext wird gelöscht, um Platz zu sparen.
4. **Recurse:** Der Prozess startet für Teilaufgabe 2 mit dem Wissen aus dem Fact-Token.

---

## Teil 3: Implementierungs-Plan für Jules

Dies ist die exakte Vorgabe für den Start des neuen Repositories.

### Schritt 1: Das Environment (The "Jules-Priority")

Das Projekt startet mit einem leeren Verzeichnis. Jules muss zuerst das **Bootstrapping** durchführen.

**Aufforderung an Jules:**

> Erstelle ein `bootstrap.py`, das die Ordnerstruktur (`core/`, `registry/`, `sessions/`, `thoughts/`) anlegt und eine `CONSTITUTION.md` erstellt. Installiere `click`, `pyyaml` und `jinja2`. Dies ist die Grundvoraussetzung (Environment Setup).

### Schritt 2: Die Kern-Files (Refactored DNA)

#### A. Die neue Engine (`src/arc_core/engine.py`)

Die Engine nutzt Jinja2, um Agenten-Prompts dynamisch mit Ledger-Daten zu füllen. Sie erkennt XML-Tags im Markdown, um Werkzeuge (Tools) zu triggern.

#### B. Der Navigator Agent (`registry/agents/navigator.md`)

Der Navigator ist der einzige Agent, der den gesamten Projekt-State im Blick hat. Alle anderen Agenten sehen nur das, was der Navigator ihnen im „Handoff“ übergibt.

#### C. Der SDD-Controller

Wir übernehmen die SDD-Workflows 01-05 aus dem [Original-Repo](https://www.google.com/search?q=https://github.com/netzkontrast/Gemini-cli-Jules-starter/tree/main/src/context_flow/commands/sdd), transformieren sie aber in **automatisierte State-Transitions**.

---

## Teil 4: Master-Prompt für Jules (The Execution)

Kopiere diesen Block als finalen Instruktions-Satz für Jules:

> **PROMPT FÜR DIE NÄCHSTE SESSION:**
> Du bist das **A.R.C. Operating System**. Dein Ziel ist es, das Jules-Projekt in einem neuen, leeren Repository zu initialisieren.
> **Referenz-Architektur:** [Gemini-cli-Jules-starter](https://github.com/netzkontrast/Gemini-cli-Jules-starter/tree/main)
> **DEINE ERSTEN SCHRITTE:**
> 1. **Environment Setup:** Erstelle ein `bootstrap.py` Skript, das die Verzeichnisstruktur für Engine, Registry und Thoughts anlegt. Führe es aus.
> 2. **Governance:** Erstelle eine `CONSTITUTION.md` in `specs/`. Sie muss das Prinzip der **Kontext-Ökonomie** (Automatischer Handoff bei 40% Token-Usage) und die **Wahrheit im Ledger** (Alle Entscheidungen müssen dokumentiert sein) enthalten.
> 3. **Engine-Core:** Implementiere eine `ARCEngine`, die Markdown-Dateien parst, Frontmatter extrahiert und XML-basierte Instruktionen (`<objective>`, `<step>`) versteht.
> 4. **Recursive Flow:** Implementiere das **Origami-Protokoll**. Wenn ein Agent eine Aufgabe erledigt, muss die Engine eine `SUMMARY.md` verlangen, die alle unwichtigen Details löscht und nur die architektonischen Fakten für den nächsten Agenten bewahrt.
> 5. **Initial Workflow:** Erstelle den `/specify` Befehl (basierend auf `sdd/01-specify.md`), der eine User-Idee in eine hochpräzise XML-Spezifikation übersetzt.
>
>
> **WICHTIG:** Bevor du Code generierst, bestätige, dass das Environment (Pfade, Python-Lib-Checks) bereit ist. Starte JEDEN Task mit einer Pareto-Analyse der notwendigen Schritte.

### Zusammenfassung für Jules:

Jules, dein neues System wird nicht mehr durch riesige Textwüsten blockiert. Durch die **rekursive Abstraktion** (Falten von Kontext) bleibt deine KI immer scharf und präzise, egal wie groß das Projekt wird.

**Soll ich dir jetzt das erste `bootstrap.py` Skript im Detail schreiben, damit du sofort starten kannst?**
