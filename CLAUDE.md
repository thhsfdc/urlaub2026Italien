# CLAUDE.md — Amalfi Roadtrip 2026 Reiseplanung

> Steuerungsdokument für Claude Code. Diese Datei beschreibt die Struktur des Repositories und definiert, wie Claude mit den Daten umgeht.

## 🎯 Projekt-Ziel

Detaillierte Reiseplanung für einen Roadtrip mit BMW i4 (BEV) von Ottobrunn nach Süditalien (Amalfiküste/Salerno) und zurück, mit:
- Festen Datums-Constraints
- Optimierter Route unter EV-Reichweite-Beschränkungen
- Vergleich von Unterkunfts-Optionen (Camping/Airbnb/Hotel)
- Tagesplänen mit Aktivitäten
- Budget-Übersicht

**Zeitraum:** 18. September – 2. Oktober 2026
**Personen:** 2
**Fahrzeug:** BMW i4 (BEV, ~380 km Reichweite, 20 kWh/100 km, CCS DC)

## 📁 Repository-Struktur

```
amalfi-roadtrip-2026/
├── CLAUDE.md                    # Diese Datei (Steuerung)
├── input/                       # User-Input (manuell editiert)
│   ├── trip-dates.md           # Datums-Tabelle, fix
│   ├── vehicle.md              # Fahrzeug-Specs, Lade-Infos
│   ├── accommodations.md       # Quartiere mit Alternativen + Auswahl
│   └── activities.md           # Ausflugs-Optionen pro Location + Auswahl
├── output/                      # Claude generiert (nicht manuell editieren)
│   ├── trip-plan.md            # Finaler Reiseplan (komplett gerechnet)
│   ├── trip-plan.pdf           # PDF-Version (optional)
│   └── budget.md               # Budget-Aufschlüsselung
└── archive/                     # Alte Versionen
```

## 🔄 Workflow für Claude Code

Wenn der User den Plan aktualisieren möchte:

1. **Lies alle Dateien in `input/`** in dieser Reihenfolge:
   - `trip-dates.md` → fixe Eckdaten
   - `vehicle.md` → Lade-Constraints
   - `accommodations.md` → ausgewählte Unterkünfte (markiert mit `[X] AUSGEWÄHLT`)
   - `activities.md` → ausgewählte Aktivitäten pro Tag

2. **Validiere die Logik:**
   - Stimmen die Wochentage mit den Daten überein?
   - Ergibt die Nächte-Anzahl die Reise-Dauer?
   - Sind die Fahretappen mit BMW i4 + Sonnenuntergang machbar?
   - Ankunftszeit-Regel: vor Sonnenuntergang (außer wenn explizit erlaubt)

3. **Berechne Reisezeiten:**
   - Fahrzeit-Formel: `km / 90 km/h * 60 = min` (Italien Autobahn-Realdurchschnitt)
   - Ladestopps: alle ~280 km, je 35 Min, kombiniert mit Pausen
   - Sonnenuntergang Italien Ende Sept: ~19:15, Anfang Okt: ~18:50

4. **Schreibe `output/trip-plan.md`** mit:
   - Übersichtstabelle aller Etappen
   - Detaillierte Tagespläne (Stundenraster)
   - Ladeplan
   - Budget-Zusammenfassung
   - Buchungs-Prioritätsliste

5. **Markiere offene Punkte** mit `⚠️ TODO:` oder `❓ KLÄREN:` damit der User sie sieht.

## 🛠 Konventionen

### Datums-Format
- Verwende immer `DD.MM.YYYY` (deutsch)
- Wochentag in Deutsch abgekürzt: Mo/Di/Mi/Do/Fr/Sa/So

### Auswahl-Markierung
In `accommodations.md` und `activities.md` werden Optionen so markiert:
```markdown
- [X] **AUSGEWÄHLT:** Hotel XYZ — €100/N
- [ ] Alternative 1: Hotel ABC — €120/N
- [ ] Alternative 2: Camping DEF — €35/N
```

Claude verwendet ausschließlich die mit `[X]` markierten Optionen für den finalen Plan.

### Preise
- Immer in € (Euro)
- Pro Nacht für 2 Personen
- Quelle/Schätzungs-Datum vermerken

### Verkehrsmittel-Symbole
- 🚗 Auto
- 🚂 Zug
- 🚢 Fähre
- 🚶 zu Fuß
- ⚡ Ladestopp

### Tag-Typ-Klassifikation
- `Fahrtag` — primär Strecke
- `Outdoor` — Strand/Wandern/Küste
- `Kultur` — Museen/Ausgrabungen
- `Stadt` — Stadterkundung
- `FREI` — kein Pflicht-Programm
- `Halbtag` — nur halber Tag Programm

## ⚙️ Globale Regeln

1. **Ankunft im Hellen:** Alle Etappen müssen vor Sonnenuntergang ankommen, AUSSER wenn in `trip-dates.md` explizit "Ausnahme: Ankunft in Dunkelheit OK" markiert ist.

2. **EV-Reichweite:** Bei jeder Etappe >280 km muss mindestens 1 Ladestopp eingeplant werden. 100% Ladung in Neapel vor Süditalien-Etappen wegen schlechter DC-Lader-Abdeckung südlich.

3. **Wochentage prüfen:** Museums-Tagesausflüge nicht montags planen (viele geschlossen). Pompeii ausnahmsweise montags = ruhiger.

4. **Frühstart Amalfiküste SP163:** Wenn Amalfi/Positano-Ausflug, muss Abfahrt vor 7:00 sein (sonst Reisebus-Stau).

5. **Capri-Fähren im Oktober:** Reduzierter Fahrplan, vorab prüfen.

## 📝 Update-Workflow für User

```bash
# 1. Input-Dateien manuell editieren
vim input/accommodations.md     # z.B. Auswahl ändern

# 2. Claude Code starten und sagen:
"Aktualisiere den Reiseplan basierend auf den input/ Dateien"

# 3. Claude liest alles ein, prüft Konsistenz, schreibt output/trip-plan.md neu
```

## 🚨 Bekannte Constraints (Stand: 19.04.2026)

- **Abfahrt Kirchberg Di 22.9 erst ab 15:00 möglich**
- **Ferienwohnung muss eine Küche haben** (Selbstversorgung wichtig)
- **Ankunft Ottobrunn spätestens Sa 3.10**
- **Heimfahrt Salerno→Ottobrunn bis Mitternacht akzeptiert** (User-Entscheidung)

## 📞 Wichtige Kontakte

| Unterkunft | Kontakt |
|---|---|
| Ferienwhg. Weissman Kirchberg | siehe input/accommodations.md |
| Bellavista San Zeno di Montagna | siehe input/accommodations.md |
| Hotel Loriana Bolsena | siehe input/accommodations.md |
| Tenuta Croce Salerno | siehe input/accommodations.md |

---

*Diese Datei wird vom User gepflegt und definiert die Spielregeln für Claude.*
