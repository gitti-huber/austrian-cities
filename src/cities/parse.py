def parse_year(value):  
    """
    Konvertiert einen Zellenwert aus 'Markt seit' / 'Stadt seit' in ein int-Jahr.  
      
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