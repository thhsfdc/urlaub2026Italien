# Fahrzeug & Lade-Infos

> Technische Daten des Fahrzeugs und Lade-Annahmen für die Routen-Berechnung.

## 🚗 Fahrzeug

| | |
|---|---|
| **Modell** | BMW i4 |
| **Typ** | BEV (Battery Electric Vehicle) |
| **Länge** | 4,78 m |
| **Reichweite (Praxis)** | ~380 km bei gemischter Fahrweise |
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
| Position | Bedeutung |
|---|---|
| **Ionity A22 Trento** | Erster Stop nach Brenner (Hinfahrt) |
| **Ionity A1 Modena Nord** | Zentral Norditalien |
| **Ionity A1 Firenze Nord** | Toskana |
| **Ionity A3 Neapel** | ‼️ PFLICHT: 100% laden, danach kaum DC-Lader nach Süden |
| **Ionity A1 Caserta** | Erster Stop Rückreise aus Süden |

## 📊 Berechnungs-Formel für Etappen

Für Claude bei Routen-Berechnung:

```
Fahrzeit (min) = Distanz (km) / 90 * 60
   (90 km/h = realistischer Italien-Autobahn-Durchschnitt inkl. Maut/Pausen)

Anzahl Ladestopps = floor((Distanz - 200) / 280) + 1, falls Distanz > 200 km
   (Erste Reichweite ~380 km, danach Buffer für 200-280 km bis nächstem Stop)

Ladezeit pro Stop = 35 Min (kombinieren mit Pause/Essen)

Pause (Essen) = 30 Min für Etappen > 400 km, sonst 15 Min

Gesamtzeit = Fahrzeit + (Anzahl Stopps × 35) + Pause
```

## 🅿️ Parken Süditalien

- Tenuta Croce: ✅ Eigener Parkplatz auf Grundstück (laut Bewertungen sicher)
- Pompeii: €15+/Tag, oft voll → besser per Zug ab Salerno
- Neapel Centrum: nicht empfehlenswert → Zug nutzen
- Capri: Auto bleibt am Festland (Salerno Hafen), Fähre rüber

## 📱 Apps zum Installieren

- **PlugShare** — Lade-Stations-Karte mit Bewertungen
- **A Better Routeplanner (ABRP)** — EV-Routenplaner
- **Ionity App** — direkter Anbieter-Zugang
- **MyBMW App** — Fahrzeug-Status, Vorklimatisierung
