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

## Git-Log des Entwicklungsverlaufs vom 25.05.2026

Zur Dokumentation der Umsetzung ist nachfolgend der Original-Output des Befehls  
`git --no-pager log --all --since="2026-05-25 00:00" --stat` eingefügt.

```text
PS C:\Users\sandr\Documents\GitHub\cities2026> git --no-pager log --all --since="2026-05-25 00:00" --stat
commit bbf3a76b4167c432cb729b1181a4edafbb33afde (HEAD -> @ziagos/aufgabe3)
Author: Sandra Ziagos <sandra.ziagos@gmail.com>
Date:   Mon May 25 21:31:35 2026 +0200

    Improve web app filter interaction

 aufgabe3_web/assets/js/map.js        | 9 +++++++++
 aufgabe3_web/assets/js/playground.js | 9 +++++++++
 2 files changed, 18 insertions(+)

commit 5b3d89e05d3544bb18761d722c761dbadad1bb62
Author: Sandra Ziagos <sandra.ziagos@gmail.com>
Date:   Mon May 25 20:17:42 2026 +0200

    Update README and refine web app index page

 README_aufgabe3.md      | 6 +++++-
 aufgabe3_web/index.html | 2 +-
 2 files changed, 6 insertions(+), 2 deletions(-)

commit 8e8f7c47a1e3426e5a45dab752345c52c4bdac4d
Author: Sandra Ziagos <sandra.ziagos@gmail.com>
Date:   Mon May 25 19:54:37 2026 +0200

    Refine web app styling and page content

 aufgabe3_web/assets/css/style.css | 406 +++++++++++++++++++++++++++++++-------
 aufgabe3_web/index.html           |   4 +-
 aufgabe3_web/map.html             |  15 +-
 aufgabe3_web/playground.html      |   8 +-
 4 files changed, 353 insertions(+), 80 deletions(-)

commit 7fb62538aee2b31ff8314eb85b2a1392343430fa
Author: Sandra Ziagos <sandra.ziagos@gmail.com>
Date:   Mon May 25 18:55:06 2026 +0200

    Update README for Aufgabe 3

 README_aufgabe3.md | 71 +++++++++++++++++++++++++++++++++++++++++++++++++++++-
 1 file changed, 70 insertions(+), 1 deletion(-)

commit f551732f63f23ff0e7c55d9824c471f3124495d1
Author: Sandra Ziagos <sandra.ziagos@gmail.com>
Date:   Mon May 25 18:43:55 2026 +0200

    Add Aufgabe 3 web application files

 aufgabe3_web/.nojekyll                             |    0
 aufgabe3_web/assets/css/style.css                  |  117 +
 .../assets/data/cities_austria_analysis.json       | 3282 +++++++++++++++++++
 aufgabe3_web/assets/data/cities_austria_map.json   | 3285 ++++++++++++++++++++
 aufgabe3_web/assets/data/meta.json                 |    7 +
 aufgabe3_web/assets/geo/gemeinden_999_geo.json     | 2125 +++++++++++++
 aufgabe3_web/assets/img/plot_cities_per_state.png  |  Bin 0 -> 55730 bytes
 .../assets/img/plot_top10_growth_2011_2025.png     |  Bin 0 -> 64551 bytes
 aufgabe3_web/assets/img/plot_top10_popreg_2025.png |  Bin 0 -> 57915 bytes
 aufgabe3_web/assets/js/main.js                     |   32 +
 aufgabe3_web/assets/js/map.js                      |  179 ++
 aufgabe3_web/assets/js/playground.js               |  148 +
 aufgabe3_web/index.html                            |  100 +
 aufgabe3_web/map.html                              |   67 +
 aufgabe3_web/playground.html                       |  102 +
 15 files changed, 9444 insertions(+)

commit 490ad0dbd5159c4dcd10ee9ead0bf60d86751951
Author: Sandra Ziagos <sandra.ziagos@gmail.com>
Date:   Mon May 25 18:13:54 2026 +0200

    Add documentation for Aufgabe 3

 README_aufgabe3.md | 175 +++++++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 175 insertions(+)

commit b7e685422bb59324cc264e05852cadfb5f1df76d
Author: Sandra Ziagos <sandra.ziagos@gmail.com>
Date:   Mon May 25 18:05:01 2026 +0200

    Add query script

 query.py | 76 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 76 insertions(+)

commit b60ec110a9d8c16753ba478bf58a1da935f46eda
Author: Sandra Ziagos <sandra.ziagos@gmail.com>
Date:   Mon May 25 17:38:38 2026 +0200

    Move CSV reader into package and add tests

 read_from_csv.py => src/cities/read_from_csv.py | 32 ++++++++++++++-----------
 tests/test_read_from_csv.py                     | 24 +++++++++++++++++++
 2 files changed, 42 insertions(+), 14 deletions(-)

commit 03c2d89ac0c77c9e7ae2e574b5e80a002e828de2
Author: Sandra Ziagos <sandra.ziagos@gmail.com>
Date:   Mon May 25 17:28:44 2026 +0200

    Update dataclass City and add State tests

 src/cities/city.py  |  19 ++++++--
 tests/test_city.py  | 127 +++++++++++++++++++++++++++++++++++-----------------
 tests/test_state.py |  27 +++++++++++
 3 files changed, 128 insertions(+), 45 deletions(-)

commit 9b41ec6e1203d43e57fb0f8fa4f821fb4a2d8c03 (@ziagos/aufgabe1)
Author: Sandra Ziagos <sandra.ziagos@gmail.com>
Date:   Mon May 25 17:11:38 2026 +0200

    Add year_to_int utility with tests

 src/cities/utils.py | 17 +++++++++++++++++
 tests/test_utils.py | 24 ++++++++++++++++++++++++
 2 files changed, 41 insertions(+)

commit 5eb5077736257556264559aca806b3432e18d51d (@ziagos/aufgabe2)
Author: Sandra Ziagos <sandra.ziagos@gmail.com>
Date:   Mon May 25 17:05:38 2026 +0200

    Extend City with 2001 population and add is_growing

 src/cities/city.py |  58 +++++++++++++++++++------------
 tests/test_city.py | 100 +++++++++++++++++++++++++++++++----------------------
 2 files changed, 95 insertions(+), 63 deletions(-)
PS C:\Users\sandr\Documents\GitHub\cities2026> (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& c:\Users\sandr\Documents\GitHub\cities2026\.venv\Scripts\Activate.ps1)
(cities) PS C:\Users\sandr\Documents\GitHub\cities2026>
