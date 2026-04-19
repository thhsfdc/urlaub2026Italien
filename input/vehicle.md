# Fahrzeug & Lade-Infos

> Technische Daten des Fahrzeugs und Lade-Annahmen für die Routen-Berechnung.

## 🚗 Fahrzeug

| | |
|---|---|
| **Modell** | BMW i4 |
| **Typ** | BEV (Battery Electric Vehicle) |
| **Länge** | 4,78 m |
| **Reichweite (Praxis Autobahn)** | ~330 km |
| **Reichweite (Praxis gemischt/Stadt)** | ~350 km |
| **Reichweite (WLTP)** | ~380 km (nicht für Planung verwenden) |
| **Verbrauch** | ~20 kWh / 100 km Autobahn |
| **Lade-Standard** | CCS (Combined Charging System) |
| **DC-Ladeleistung max** | bis 200 kW |
| **AC-Ladeleistung** | bis 11 kW |

## ⚡ Lade-Strategie

### DC-Schnellladen (Autobahn)
- **Anbieter Präferenz:** Ionity (zuverlässig, gleichmäßige Verbreitung)
- **Backup-Apps:** PlugShare, A Better Routeplanner
- **Tarif Schätzung:** ~€0,50/kWh
- **Typischer Stop:** 25–35 Min für 25–30 kWh (deckt ~150 km)

### AC-Laden (Übernachtung)
- **Wo möglich:** 230V Steckdose bei Unterkunft (ca. 3-4 kW)
- **Vorab anfragen:** Beim Host vor Buchung bestätigen
- **Kosten:** ~€0,25/kWh oder im Übernachtungspreis enthalten
- **Pro Nacht:** ~20-30 kWh möglich (8-10h Ladezeit)

### Kritische Lade-Punkte für diese Reise

> ⚠️ **NEU EVALUIEREN:** Diese Punkte wurden manuell eingetragen und müssen bei der nächsten Routen-Berechnung per OCM/OSRM-API verifiziert werden. Bitte `🔎 verifiziert:` Datum ergänzen sobald geprüft.

| Position | Bedeutung | Status |
|---|---|---|
| **Ionity A22 Trento** | Erster Stop nach Brenner (Hinfahrt) | 🔎 verifiziert: ❌ ausstehend |
| **Ionity A1 Modena Nord** | Zentral Norditalien | 🔎 verifiziert: ❌ ausstehend |
| **Ionity A1 Firenze Nord** | Toskana | 🔎 verifiziert: ❌ ausstehend |
| **Ionity A3 Neapel** | ‼️ PFLICHT: 100% laden, danach kaum DC-Lader nach Süden | 🔎 verifiziert: ❌ ausstehend |
| **Ionity A1 Caserta** | Erster Stop Rückreise aus Süden | 🔎 verifiziert: ❌ ausstehend |

## 📊 Berechnungs-Formel für Etappen

Für Claude bei Routen-Berechnung:

```
Fahrzeit (min) = Distanz (km) / 90 * 60
   (90 km/h = realistischer Italien-Autobahn-Durchschnitt inkl. Maut/Pausen)

Anzahl Ladestopps = floor((Distanz - 250) / 280) + 1, falls Distanz > 250 km
   (Praxisreichweite AB ~330 km, mit 80 km Puffer → spätestens bei 250 km laden)

Ladezeit pro Stop = 35 Min (kombinieren mit Pause/Essen)

Pause (Essen) = 30 Min für Etappen > 400 km, sonst 15 Min

Gesamtzeit = Fahrzeit + (Anzahl Stopps × 35) + Pause
```

## 🅿️ Parken Süditalien

muss ermittelt werden basierend auf den Quartier und Ausflugs-Zielen

## 📱 Apps zum Installieren

- **PlugShare** — Lade-Stations-Karte mit Bewertungen
- **A Better Routeplanner (ABRP)** — EV-Routenplaner
- **Ionity App** — direkter Anbieter-Zugang
- **MyBMW App** — Fahrzeug-Status, Vorklimatisierung
