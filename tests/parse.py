def parse_year(value):  
    """Konvertiert einen Zellenwert aus 'Markt seit' / 'Stadt seit' in ein int-Jahr.  
      
    Regeln:  
    - Nicht-Ziffern werden entfernt.  
    - Falls mehr als 4 Ziffern: von hinten kürzen, bis len <= 4.  
    - Leere oder ungültige Werte -> None.  
    """  
    if value is None:  
        return None  
  
    s = str(value).strip()  
    if s.lower() == "none" or s == "":  
        return None  
  
    # nur Ziffern behalten  
    digits = ""  
    for ch in s:  
        if ch.isdigit():  
            digits += ch  
  
    if digits == "":  
        return None  
  
    # falls mehr als 4 Ziffern: von hinten kürzen  
    while len(digits) > 4:  
        digits = digits[:-1]  
  
    return int(digits)  
  
  
# "Einfacher Unittest" ohne unittest-Modul  
def test_parse_year():  
    # Hier kannst du beliebig viele Testfälle ergänzen  
    if parse_year("1633 (?)") != 1633:  
        print("Fehler: '1633 (?)' sollte 1633 ergeben")  
    if parse_year("ca. 1260") != 1260:  
        print("Fehler: 'ca. 1260' sollte 1260 ergeben")  
    if parse_year("1265/67") != 1265:  
        print("Fehler: '1265/67' sollte 1265 ergeben")  
    if parse_year("1185/1232") != 1185:  
        print("Fehler: '1185/1232' sollte 1185 ergeben")  
    if parse_year("16484") != 1648:  
        print("Fehler: '16484' sollte 1648 ergeben")  
    if parse_year("") is not None:  
        print("Fehler: '' sollte None ergeben")  
    if parse_year(None) is not None:  
        print("Fehler: None sollte None ergeben")  
  
    print("Tests fertig (falls keine Fehlermeldung oben steht, sind alle Tests ok).")  
  
  
# sorgt dafür, dass die Tests nur laufen,  
# wenn du die Datei direkt startest:  python parse_year_test.py  
if __name__ == "__main__":  
    test_parse_year()  