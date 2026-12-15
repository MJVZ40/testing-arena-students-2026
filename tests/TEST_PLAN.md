
# Testplan

## parse_time
- Gewöhnlich: "14:21"->861, "00:00"->0, "23:59"->1439
- Schreibweisen: "9:05", "09:05", "9:5" gültig
- Grenzwerte: "23:59" gültig; "24:00", "00:60" ungültig; "-1:00" ungültig
- Spezial: "0:0" -> 0
- Ungültig: "", "1421", "14:21:00", "14::21", ":", "14:", ":21", "ab:cd", "14:xx", "1.5:30", " "
- Seiteneffekte: keine

## parse_measurement
- Gewöhnlich: "Köln;14:21;21.7"
- Whitespace: " Köln ; 14:21 ; 21.7 "
- Spezial: negative Temperatur, "21" (int-Text -> float), "1e1", Stadt mit Leerzeichen/Umlauten, extreme Temperaturen (keine Plausibilitätsprüfung)
- Ungültig: 2 oder 4 Felder, leerer/whitespace-Stadtname, ungültige Zeit, Temperatur "abc"/"", Nicht-String (None, 42)
- Rückgabe: Tupel (str, int, float)

## filter_by_temperature
- Gewöhnlich: Teilmenge im Bereich
- Grenzwerte: lower und upper inklusiv; lower == upper
- Spezial: leere Liste, keine Treffer, alle Treffer, Duplikate bleiben, Reihenfolge bleibt
- Ungültig: lower > upper -> ValueError
- Seiteneffekte: Eingabe unverändert; Ergebnis ist neue Liste (auch bei allen Treffern)

## average_temperature
- Gewöhnlich: Mittel über mehrere Messungen einer Stadt
- Spezial: genau eine Messung; andere Städte ignoriert; Duplikate zählen doppelt; negative Werte
- Case-sensitive: "köln" != "Köln"; exakter Vergleich (kein Trim, kein Teilstring)
- Ungültig: unbekannte Stadt, leere Liste -> ValueError
- Seiteneffekte: Eingabe unverändert

## hottest_measurement
- Gewöhnlich: eindeutiges Maximum
- Spezial: eine Messung; alle negativ; Gleichstand -> früheste Uhrzeit (auch wenn spätere Messung zuerst in der Liste steht); Gleichstand bei Temperatur und Zeit -> zuerst vorkommende (Identität mit `is`)
- Ungültig: leere Liste -> ValueError
- Seiteneffekte: Reihenfolge/Inhalt der Eingabe unverändert