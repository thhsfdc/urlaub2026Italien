# Amalfi Roadtrip 2026 — Repository Guide

## 📂 Was ist hier drin?

Dies ist ein selbsterhaltendes Repository für die Reiseplanung. Du editierst die Input-Dateien manuell, Claude Code generiert die finale Ausgabe.

## 🚀 So benutzt du es

### 1. Setup (einmalig)

```bash
git clone <dein-repo>
cd amalfi-roadtrip-2026
```

### 2. Input ändern

Editiere eine der Dateien in `input/`:

```bash
vim input/accommodations.md     # z.B. neue Unterkunft auswählen
vim input/activities.md         # Aktivitäten umsortieren
vim input/trip-dates.md         # Termine ändern (selten!)
vim input/vehicle.md            # Fahrzeug-Daten (selten!)
```

### 3. Claude Code aufrufen

Im Repo-Verzeichnis Claude Code starten:

```bash
claude
```

Dann einfach sagen:

> "Aktualisiere den Reiseplan basierend auf den Änderungen in input/"

Claude liest CLAUDE.md, dann alle input/-Dateien, validiert die Logik und schreibt `output/trip-plan.md` neu.

### 4. Ergebnis prüfen

```bash
cat output/trip-plan.md
```

## 📝 Konventionen

### Auswahl-Markierung

In `accommodations.md` und `activities.md`:

```markdown
- [X] **AUSGEWÄHLT:** Hotel XYZ — €100/N
- [ ] Alternative: Hotel ABC — €120/N
```

Claude verwendet nur Optionen mit `[X]`.

### Wenn du eine Alternative wählen willst

Einfach das `[X]` umsetzen:

```markdown
- [ ] Hotel XYZ — €100/N
- [X] **AUSGEWÄHLT:** Hotel ABC — €120/N
```

Nächster Claude-Aufruf rechnet automatisch mit der neuen Auswahl.

## 🔄 Typische Workflows

### Workflow A: Unterkunft wechseln
1. `vim input/accommodations.md` → `[X]` umsetzen
2. Claude Code: "Aktualisiere den Plan"
3. Fertig — neue Preise und Hinweise im output

### Workflow B: Aktivität tauschen
1. `vim input/activities.md` → bei betroffenem Tag `[X]` umsetzen
2. Claude Code: "Aktualisiere den Plan"
3. Fertig — neuer Tagesablauf im output

### Workflow C: Datums-Änderung
1. `vim input/trip-dates.md` → Etappen-Tabelle ändern
2. Claude Code: "Prüfe Konsistenz und aktualisiere alles"
3. Claude warnt bei Konflikten (z.B. Anzahl Nächte stimmt nicht mehr)

## 🗂 Output-Dateien

Werden von Claude generiert — **nicht manuell editieren!** (Wird sonst beim nächsten Update überschrieben)

- `output/trip-plan.md` — Hauptdokument: kompletter Reiseplan
- `output/budget.md` — Budget-Aufschlüsselung (optional)
- `output/trip-plan.pdf` — PDF-Version (optional)

## 🔧 Erweitern

Wenn du neue Dateitypen brauchst (z.B. `input/contacts.md` für Telefonnummern, `input/packing-list.md` für Packliste), dann:

1. Datei in `input/` anlegen
2. CLAUDE.md ergänzen: Datei in der Repository-Struktur erwähnen + erklären, wie Claude sie nutzen soll
3. Nächster Claude-Aufruf berücksichtigt sie

## 📚 Weiterführendes

- Markdown-Cheatsheet: https://www.markdownguide.org/cheat-sheet/
- Claude Code Docs: https://docs.claude.com/en/docs/claude-code
