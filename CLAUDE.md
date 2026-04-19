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
**Fahrzeug:** BMW i4 (BEV, Reichweite: ~330 km Autobahn / ~350 km gemischt, 20 kWh/100 km, CCS DC)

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
   - Ankunftszeit-Regel: vor Sonnenuntergang (außer wenn explizit erlaubt) — **Ausnahme: Heimfahrt Salerno→Ottobrunn, Ankunft bis Mitternacht akzeptiert**

3. **Berechne Reisezeiten:**
   - Fahrzeit-Formel: `km / 90 km/h * 60 = min` (Fallback-Schätzung, nur wenn API nicht verfügbar)
   - **Bevorzugt: Echte Fahrzeiten per Routing-API** (siehe Abschnitt "Routing-APIs" unten)
   - Ladestopps: alle ~280 km, je 35 Min, kombiniert mit Pausen
   - Sonnenuntergang Italien Ende Sept: ~19:15, Anfang Okt: ~18:50

4. **Schreibe `output/trip-plan.md`** mit:
   - Übersichtstabelle aller Etappen
   - Detaillierte Tagespläne (Stundenraster)
   - Ladeplan
   - Budget-Zusammenfassung
   - Buchungs-Prioritätsliste

5. **Markiere offene Punkte** mit `⚠️ TODO:` oder `❓ KLÄREN:` damit der User sie sieht.

## 🔍 Webrecherche-Pflicht

### Regel
Für **alle Unterkünfte und Ausflugsziele** gilt:
- WebSearch ist **Pflicht** vor jeder Empfehlung oder Preisangabe
- Quellenangabe (URL + Abrufdatum) muss direkt beim Eintrag vermerkt werden
- Format: `🔗 Quelle: [Name](URL) — abgerufen DD.MM.YYYY`

### Cache-Mechanismus (kein doppeltes Suchen)
Um wiederholte Suchen am selben Tag zu vermeiden, werden Recherche-Ergebnisse direkt in den Input-Dateien gecacht:

- **Unterkünfte:** Recherche-Ergebnis in `input/accommodations.md` beim jeweiligen Eintrag ergänzen, mit Markierung `🔎 recherchiert: DD.MM.YYYY`
- **Aktivitäten:** Recherche-Ergebnis in `input/activities.md` beim jeweiligen Eintrag ergänzen, mit Markierung `🔎 recherchiert: DD.MM.YYYY`

Wenn Claude eine Unterkunft oder ein Ausflugsziel bearbeitet und `🔎 recherchiert:` mit dem **heutigen Datum** bereits vorhanden ist → Recherche überspringen, gecachte Daten verwenden.

### Cache-Format in den Input-Dateien
```markdown
- [X] **AUSGEWÄHLT: Hotel XYZ**
  - Preis: €120/N (2 Personen)
  - 🔎 recherchiert: 19.04.2026
  - 🔗 Quelle: [booking.com](https://booking.com/...) — abgerufen 19.04.2026
  - 🔗 Quelle: [hotel-xyz.com](https://hotel-xyz.com) — abgerufen 19.04.2026
  - Notizen: Frühstück inklusive, kostenloser Parkplatz, Küche vorhanden ✅
```

---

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

## 🗺️ Routing-APIs für Fahrzeitberechnung

Für echte Fahrzeiten (inkl. Autobahn, Bergstrecken, Verkehr) diese APIs in folgender Priorität nutzen:

### 1. OSRM (Open Source Routing Machine) — bevorzugt
- **Endpoint:** `http://router.project-osrm.org/route/v1/driving/{lon1},{lat1};{lon2},{lat2}?overview=false`
- Kein API-Key erforderlich
- Gibt `duration` (Sekunden) und `distance` (Meter) zurück
- Beispiel: Ottobrunn → Innsbruck:
  ```
  http://router.project-osrm.org/route/v1/driving/11.6603,48.0767;11.3933,47.2673?overview=false
  ```

### 2. OpenRouteService (ORS) — Fallback
- **Endpoint:** `https://api.openrouteservice.org/v2/directions/driving-car`
- API-Key erforderlich (kostenlos auf openrouteservice.org registrieren)
- Unterstützt Wegpunkte, Vermeidung von Mautstraßen etc.

### Verwendung in Claude
- Bei jeder Etappen-Berechnung: OSRM-API per `WebFetch` aufrufen
- Koordinaten aus bekannten Orten ableiten oder per WebSearch ermitteln
- `duration` in Sekunden → `/ 60` → Minuten, dann auf 5 Min runden
- Ergebnis mit Formel-Schätzung vergleichen; bei >15% Abweichung Hinweis `⚠️` setzen
- Ladezeit und Pausen separat addieren (nicht im Routing enthalten)

### Koordinaten häufiger Orte dieser Reise
| Ort | Koordinaten (lon, lat) |
|-----|------------------------|
| Ottobrunn | 11.6603, 48.0767 |
| Kirchberg in Tirol | 12.3034, 47.4497 |
| Innsbruck | 11.3933, 47.2673 |
| Bozen/Bolzano | 11.3376, 46.4983 |
| San Zeno di Montagna | 10.8697, 45.6167 |
| Bolsena | 11.9895, 42.6440 |
| Salerno | 14.7681, 40.6824 |
| Neapel/Napoli | 14.2681, 40.8518 |
| Positano | 14.4849, 40.6282 |
| Amalfi | 14.6027, 40.6340 |

### Ladestation-Suche via API

Für CCS-DC-Ladestationen entlang der Route diese APIs nutzen:

#### 1. Open Charge Map (OCM) — bevorzugt
- **Endpoint:** `https://api.openchargemap.io/v3/poi/?output=json&latitude={lat}&longitude={lon}&distance=15&distanceunit=KM&connectiontypeid=33&minpowerkw=50&maxresults=10&compact=true`
- Kein API-Key erforderlich (Rate-Limit großzügig für Einzelabfragen)
- `connectiontypeid=33` = CCS (Combo Type 2) — passend für BMW i4
- `minpowerkw=50` = nur DC-Schnelllader (≥50 kW)
- Gibt zurück: Name, Adresse, Anzahl Ladepunkte, max. kW, Betreiber

#### 2. Overpass API (OpenStreetMap) — Fallback
- **Endpoint:** `https://overpass-api.de/api/interpreter`
- POST-Body (Beispiel, 15 km Radius um Koordinate):
  ```
  [out:json];node["amenity"="charging_station"]["socket:type2_combo"](around:15000,{lat},{lon});out body;
  ```
- Kostenlos, kein Key, aber weniger strukturierte Daten als OCM

#### Verwendung in Claude
- Ladestopps bei Etappen >280 km: mindestens 1 Station zwischen Start und Ziel suchen
- Suchradius: 15 km um die Autobahn-Mittelpunkt-Koordinate der Etappe
- Kriterien: CCS, ≥50 kW, idealerweise bekannte Betreiber (Ionity, EnBW, Fastned, Enel X)
- Ergebnis im Reiseplan angeben: Name, Ort, ca. kW, Betreiber

---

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
