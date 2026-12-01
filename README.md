# RentFlow

RentFlow to konsolowy system wypożyczeń sprzętu uczelni. Pracownik działu
obsługi sprzętu może przeglądać wypożyczenia, sprawdzać ich szczegóły, rejestrować
nowe wypożyczenia i zwroty oraz wyświetlać prosty raport. Dane osób, sprzętu
i wypożyczeń są przechowywane w lokalnych plikach JSON w katalogu `data`.

Projekt służy do ćwiczeń z przedmiotu Inżynieria programowania.

## Wymagania

- Python 3.10 lub nowszy,
- `pip`,
- terminal obsługujący UTF-8.

## Instalacja

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Linux lub macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Uruchomienie

```
python main.py
```

## Testy

```
python -m pytest
```

## Struktura projektu

| Plik | Odpowiedzialność |
|---|---|
| `main.py` | menu konsolowe i obsługa opcji (wejście/wyjście) |
| `rentals.py` | logika wypożyczeń: tworzenie, zwrot, termin, raport |
| `equipment.py` | katalog sprzętu |
| `borrowers.py` | osoby uprawnione do wypożyczeń |
| `storage.py` | odczyt i zapis plików JSON |
| `validation.py` | wspólne reguły walidacji |
| `time_utils.py` | bieżąca data |
| `tests/` | testy pytest |

## Statusy wypożyczenia

- `ACTIVE` – sprzęt jest u osoby wypożyczającej,
- `RETURNED` – sprzęt został zwrócony.

Status `OVERDUE` nie jest zapisywany w danych. Aplikacja wyświetla go dla
aktywnego wypożyczenia, którego termin zwrotu minął.
