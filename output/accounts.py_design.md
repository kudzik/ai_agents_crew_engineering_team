```markdown
# Projekt systemu zarządzania kontami dla platformy symulacji handlowej

## Moduł: `accounts.py`

### Klasa: `Account`

#### Opis
Klasa `Account` reprezentuje konto użytkownika w prostym systemie zarządzania kontami na platformie symulacji handlowej. Zarządza balansami konta, transakcjami oraz portfelem akcji.

#### Atrybuty:
- `username` (str): Nazwa użytkownika konta.
- `balance` (float): Aktualny stan saldo konta.
- `portfolio` (dict): Słownik przechowujący ilości akcji posiadanych przez użytkownika, w formacie {symbol: quantity}.
- `transactions` (list): Lista transakcji dokonanych przez użytkownika, każda transakcja jest słownikiem z informacjami o dacie, typie transakcji, symbolu akcji oraz ilości.

#### Metody:

1. **`__init__(self, username: str)`**
    - Opis: Inicjalizuje nowe konto użytkownika z domyślnym saldem 0 i pustym portfelem.
    - Parametry:
        - `username`: Nazwa użytkownika.

2. **`deposit(self, amount: float) -> float`**
    - Opis: Dodaje środki do salda konta.
    - Parametry:
        - `amount`: Kwota do wpłaty, musi być większa niż 0.
    - Zwraca: Aktualne saldo po wpłacie.

3. **`withdraw(self, amount: float) -> float`**
    - Opis: Wypłaca środki z salda konta, jeśli nie prowadzi to do ujemnego salda.
    - Parametry:
        - `amount`: Kwota do wypłaty, musi być większa niż 0 i nie może przekraczać dostępnego salda.
    - Zwraca: Aktualne saldo po wypłacie.
    
4. **`buy_shares(self, symbol: str, quantity: int) -> str`**
    - Opis: Rejestruje zakup akcji, pod warunkiem, że użytkownik ma wystarczające środki.
    - Parametry:
        - `symbol`: Symbol akcji do zakupienia.
        - `quantity`: Liczba akcji do zakupu, musi być większa niż 0.
    - Zwraca: Komunikat o sukcesie lub błąd.

5. **`sell_shares(self, symbol: str, quantity: int) -> str`**
    - Opis: Rejestruje sprzedaż akcji, pod warunkiem, że użytkownik posiada wystarczającą ilość akcji.
    - Parametry:
        - `symbol`: Symbol akcji do sprzedania.
        - `quantity`: Liczba akcji do sprzedaży, musi być większa niż 0.
    - Zwraca: Komunikat o sukcesie lub błąd.

6. **`get_portfolio_value(self) -> float`**
    - Opis: Oblicza całkowitą wartość portfela użytkownika na podstawie aktualnych cen akcji.
    - Zwraca: Łączna wartość portfela.

7. **`get_profit_loss(self) -> float`**
    - Opis: Oblicza zysk lub stratę użytkownika na podstawie początkowego depozytu.
    - Zwraca: Zysk lub strata.

8. **`get_balance(self) -> float`**
    - Opis: Zwraca aktualny stan salda konta.
    - Zwraca: Aktualne saldo.

9. **`get_transaction_history(self) -> list`**
    - Opis: Zwraca listę transakcji dokonanych przez użytkownika.
    - Zwraca: Lista transakcji.

10. **`prevent_negative_balance(self, amount: float)`**
    - Opis: Zapobiega wypłacie, która spowodowałaby ujemne saldo.
    - Parametry:
        - `amount`: Kwota do sprawdzenia.

11. **`check_shares_available(self, symbol: str, quantity: int) -> bool`**
    - Opis: Sprawdza, czy użytkownik ma wystarczającą ilość akcji do sprzedaży.
    - Parametry:
        - `symbol`: Symbol akcji do sprawdzenia.
        - `quantity`: Liczba akcji do sprawdzenia.
    - Zwraca: `True` jeśli dostępne, `False` w przeciwnym razie.

### Funkcja pomocnicza: `get_share_price(symbol: str) -> float`

- Opis: Zwraca aktualną cenę akcji na podstawie podanego symbolu. Implementacja testowa zwraca stałe ceny dla AAPL, TSLA i GOOGL.
- Parametry:
    - `symbol`: Symbol akcji do sprawdzenia ceny.
- Zwraca: Cenę akcji jako float.

### Przykładowa implementacja testowa:

```python
def get_share_price(symbol: str) -> float:
    prices = {
        "AAPL": 150.00,
        "TSLA": 700.00,
        "GOOGL": 2800.00
    }
    return prices.get(symbol, 0.0)
```

## Uwagi
- Klasa `Account` jest samodzielna i zawiera wszystkie funkcjonalności wymagane przez system zarządzania kontami, gotowa do testów lub integracji z prostym interfejsem UI.
```