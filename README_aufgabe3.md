# Aufgabe 3

## Branch
`@ziagos/aufgabe3`

## Ausgangspunkt
Für diese Aufgabe wurde vom Branch `dataclass` ausgegangen.

## Aufgabenstellung
Die Aufgabe bestand aus drei Teilen:

1. Tests für die Klassen `City` und `State` schreiben und im Verzeichnis `tests` passend zu den Modulen in `src` organisieren
2. Eine Funktion schreiben, die die CSV-Datei `staedte_oesterreich.csv` einliest und ein Dictionary erzeugt, das Bundesländer auf `State`-Objekte abbildet
3. Die Klasse `City` um eine Methode `as_dict()` erweitern und das Testmodul entsprechend ergänzen

---

## Umgesetzte Änderungen

### 1. Anpassung und Erweiterung von `tests/test_city.py`
Die bestehende Testdatei `tests/test_city.py` wurde an die Dataclass-Version von `City` angepasst.

Die Datei testet jetzt vollständig:

- Initialisierung eines `City`-Objekts
- Bereinigung von Leerzeichen bei `name` und `since`
- Umwandlung von `population_2001` und `population_2025` aus Strings in Integers
- Verarbeitung von Zahlen mit Punkten und Leerzeichen
- Verhalten bei leeren Bevölkerungswerten
- `convert_since_to_int()` für diese Fälle:
  - leere Strings
  - `None`
  - `"none"`
  - normale Jahreszahlen
  - Angaben mit `ca.`
  - Angaben mit `um`
  - Angaben mit `ab`
  - Angaben mit `seit`
  - Angaben mit `/`
  - Angaben mit `-`
  - Jahrhundertangaben wie `15. Jhdt.` und `15 Jh`
- `is_growing()` für diese Fälle:
  - wachsende Stadt
  - gleichbleibende Stadt
  - schrumpfende Stadt
- `as_dict()` ohne gesetzten State
- `as_dict()` mit gesetztem State

---

### 2. Anpassung von `src/cities/city.py`
Die Klasse `City` im Dataclass-Branch wurde erweitert bzw. angepasst.

Geändert wurde:

- `__post_init__()` bereinigt jetzt `name` mit `strip()`
- `__post_init__()` bereinigt jetzt `since` mit `strip()` bzw. setzt `None`, wenn kein Wert vorhanden ist
- `population_2001` wird bei String-Eingaben in Integer umgewandelt
- `population_2025` wird bei String-Eingaben in Integer umgewandelt
- die Methode `is_growing()` ist vorhanden und wurde getestet
- die neue Methode `as_dict()` wurde ergänzt

`as_dict()` gibt ein Dictionary mit diesen Schlüsseln zurück:

- `name`
- `since`
- `population_2001`
- `population_2025`
- `state`

Wenn kein State gesetzt ist, ist der Wert von `state` gleich `None`.  
Wenn ein State gesetzt ist, wird dessen Name zurückgegeben.

---

### 3. Neues Testmodul `tests/test_state.py`
Es wurde ein neues Testmodul `tests/test_state.py` angelegt.

Diese Datei testet vollständig:

- Initialisierung eines `State`-Objekts
- Startzustand von `cities` als leere Liste
- Hinzufügen einer Stadt mit `add_city()`
- korrektes Speichern der Stadt in `state.cities`
- korrektes Setzen der Rückreferenz `city.state`

---

### 4. CSV-Funktion implementiert und verschoben
Die Funktion zum Einlesen der CSV-Datei wurde in die Paketstruktur verschoben.

Die ursprüngliche Datei `read_from_csv.py` im Projekt-Root wurde nach

`src/cities/read_from_csv.py`

verschoben.

Dort befindet sich jetzt die Funktion:

`read_states_from_csv(file_path)`

Diese Funktion:

- erwartet einen Dateinamen bzw. Dateipfad als Parameter
- liest die Datei mit `csv.DictReader`
- verarbeitet die Spalten:
  - `Stadt`
  - `Bundesland`
  - `Markt seit`
  - `Stadt seit`
  - `VZ 2001`
  - `POPREG 2025`
- erzeugt für jede Zeile ein `City`-Objekt
- verwendet `Markt seit`, falls vorhanden, sonst `Stadt seit`
- erzeugt für jedes Bundesland genau ein `State`-Objekt
- fügt jede Stadt mit `add_city()` dem passenden `State` hinzu
- gibt ein Dictionary zurück, bei dem der Schlüssel der Name des Bundeslands ist und der Wert das zugehörige `State`-Objekt

Beispiel der Rückgabestruktur:

```python
{
    "Steiermark": State(...),
    "Kärnten": State(...),
    "Wien": State(...),
}

## Zusätzliche Datei: `query.py`

Zusätzlich wurde die Datei `query.py` angelegt.

Diese Datei ist ein Demo- und Abfrageskript, das die in Aufgabe 3 implementierten Funktionen und Datenstrukturen praktisch nutzt.

Die Datei verwendet:

- `read_states_from_csv("staedte_oesterreich.csv")`
- `City`
- `State`
- `is_growing()`

Mit `query.py` können verschiedene Abfragen auf den eingelesenen Daten durchgeführt werden.

Enthalten sind diese Funktionen:

- `state_phrase(state_name)`  
  liefert die sprachlich passende Form eines Bundeslands zurück, zum Beispiel:
  - `im Burgenland`
  - `in Kärnten`
  - `in der Steiermark`

- `list_states(states)`  
  gibt alle Bundesländer aus

- `list_cities_in_state(states, state_name)`  
  gibt alle Städte eines bestimmten Bundeslands aus

- `list_cities_in_all_states(states)`  
  gibt alle Städte aller Bundesländer aus

- `count_cities_per_state(states)`  
  gibt die Anzahl der Städte pro Bundesland aus

- `list_growing_cities_in_state(states, state_name)`  
  gibt alle Städte eines bestimmten Bundeslands aus, deren Bevölkerung von 2001 bis 2025 gewachsen ist

- `list_growing_cities_in_all_states(states)`  
  gibt alle wachsenden Städte aller Bundesländer aus

- `biggest_city_per_state(states)`  
  gibt die größte Stadt jedes Bundeslands auf Basis von `population_2025` aus

Die Datei kann mit folgendem Befehl ausgeführt werden:

```bash
uv run python query.py

### 8. Zusätzliche Web-Anwendung `aufgabe3_web`

Zusätzlich wurde im Branch `@ziagos/aufgabe3` ein eigener Web-Ordner mit einer interaktiven Web-Anwendung angelegt:

`aufgabe3_web/`

Die Web-Anwendung dient dazu, die Daten aus der CSV-Datei nicht nur im Python-Code, sondern auch visuell und interaktiv darzustellen.

Die Web-Version wurde als klassische Frontend-Struktur mit HTML, CSS und JavaScript umgesetzt.

Enthalten sind unter anderem:

- `index.html`
- `playground.html`
- `map.html`
- `assets/css/style.css`
- `assets/js/main.js`
- `assets/js/playground.js`
- `assets/js/map.js`
- JSON-Dateien mit den aufbereiteten Daten
- GeoJSON-Datei für die Kartenvisualisierung
- zusätzliche Bilddateien für Diagramme

---

#### Gestaltung
Die Oberfläche wurde schlicht und professionell gestaltet.

Umgesetzt wurden dabei:
- weißer Hintergrund
- dezente, nicht zu helle Blautöne für Titel und Überschriften
- breite Inhaltsbereiche mit seitlichem Abstand
- klare visuelle Trennung einzelner Bereiche
- gut lesbare Tabellen, Karten- und Filterelemente

---

#### Inhalte und Funktionen
Die Web-Anwendung visualisiert die Daten der österreichischen Städte auf verschiedene Weise.

Dazu gehören:

- Übersicht der Daten auf einer Startseite
- interaktive Kartenansicht
- zusätzliche Analyse- bzw. Playground-Seite
- Suchfunktion
- Filter nach Bundesland
- Regler für Mindestwerte
- Darstellung wachsender und nicht wachsender Städte
- Popups bzw. Detailinformationen zu einzelnen Städten
- Visualisierung der Daten aus der CSV-Datei in Tabellen- und Kartenform

Auf der Kartenansicht werden Städte mit Koordinaten dargestellt.  
Die Koordinaten sind in den verwendeten Datendateien bereits enthalten und werden für die Marker auf der Karte genutzt.

Die Farbgebung der Marker dient zur Unterscheidung bestimmter Eigenschaften, zum Beispiel des Wachstums.

---

#### Technische Einbindung
Die Web-Anwendung wurde im Ordner `aufgabe3_web/` in das Repository integriert und auf dem Branch `@ziagos/aufgabe3` committed.

Damit gehört sie als zusätzlicher Demonstrationsteil zur Aufgabe 3.

Die Web-Version kann lokal über einen kleinen HTTP-Server gestartet werden, zum Beispiel mit:

```bash
uv run python -m http.server 8000

## KI-Unterstützung

Die Web-Oberfläche basiert auf einem mit GPT-5.4 Thinking erprompteten Entwurf, der anschließend manuell an die Anforderungen dieses Projekts angepasst und überarbeitet wurde.
