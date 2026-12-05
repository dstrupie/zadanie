# Definiujemy zmienne (jedno miejsce do modyfikacji dla każdej danej)
data = "Nov 21"
godzina = "14:32:05"
host = "serwer_glowny"
uzytkownik = "jan_kowalski"
adres = "192.0.2.50"

# Tworzymy wiersze korzystając ze zmiennych
wiersz1 = f"{data} {godzina} {host} sshd: Failed password for {uzytkownik} from {adres}"
wiersz2 = f"Uwaga administratorze! Użytkownik {uzytkownik} z adresu {adres} logował się na {host} (godzina: {godzina})."

# Wypisujemy oba wiersze
print(wiersz1)
print(wiersz2)
