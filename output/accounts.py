from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, TypedDict


class Transaction(TypedDict, total=False):
    """Reprezentuje pojedynczą transakcję na koncie."""

    type: str
    amount: float
    symbol: str
    quantity: int
    price: float


def get_share_price(symbol: str) -> float:
    """Zwraca aktualną (testową) cenę akcji dla zadanego symbolu."""

    prices = {
        "AAPL": 150.00,
        "TSLA": 700.00,
        "GOOGL": 2800.00,
    }
    return prices.get(symbol.upper(), 0.0)


@dataclass
class Account:
    """Model konta użytkownika umożliwiający podstawowe operacje inwestycyjne."""

    username: str
    initial_deposit: float = 0.0
    balance: float = field(init=False)
    portfolio: Dict[str, int] = field(default_factory=dict)
    transactions: List[Transaction] = field(default_factory=list)
    _cash_inflow: float = field(init=False)
    _cash_outflow: float = field(init=False, default=0.0)

    def __post_init__(self) -> None:
        if self.initial_deposit < 0:
            raise ValueError("Initial deposit must be non-negative.")
        self.balance = float(self.initial_deposit)
        self._cash_inflow = float(self.initial_deposit)
        if self.initial_deposit > 0:
            self._record_transaction("deposit", amount=self.initial_deposit)

    # --------------------------------------------------------------------- #
    # Operacje gotówkowe
    # --------------------------------------------------------------------- #
    def deposit(self, amount: float) -> float:
        """Wpłaca środki na konto i aktualizuje historię transakcji."""

        self._ensure_positive_amount(amount)
        self.balance += amount
        self._cash_inflow += amount
        self._record_transaction("deposit", amount=amount)
        return self.balance

    def withdraw(self, amount: float) -> float:
        """Wypłaca środki, jeżeli saldo na to pozwala."""

        self._ensure_positive_amount(amount)
        if amount > self.balance:
            raise ValueError("Insufficient funds for this operation.")
        self.balance -= amount
        self._cash_outflow += amount
        self._record_transaction("withdraw", amount=amount)
        return self.balance

    # --------------------------------------------------------------------- #
    # Operacje na portfelu
    # --------------------------------------------------------------------- #
    def buy_shares(self, symbol: str, quantity: int) -> str:
        """Kupuje akcje danego symbolu."""

        self._ensure_positive_quantity(quantity)
        price = self._resolve_share_price(symbol)
        total_cost = price * quantity
        if total_cost > self.balance:
            raise ValueError("Insufficient funds to buy shares.")
        self.balance -= total_cost
        self.portfolio[symbol] = self.portfolio.get(symbol, 0) + quantity
        self._record_transaction("buy", symbol=symbol, quantity=quantity, price=price)
        return "Shares purchased successfully."

    def sell_shares(self, symbol: str, quantity: int) -> str:
        """Sprzedaje akcje, jeśli użytkownik je posiada."""

        self._ensure_positive_quantity(quantity)
        if not self.check_shares_available(symbol, quantity):
            raise ValueError("Not enough shares available.")
        price = self._resolve_share_price(symbol)
        total_income = price * quantity
        self.balance += total_income
        self.portfolio[symbol] -= quantity
        if self.portfolio[symbol] == 0:
            del self.portfolio[symbol]
        self._record_transaction("sell", symbol=symbol, quantity=quantity, price=price)
        return "Shares sold successfully."

    # --------------------------------------------------------------------- #
    # Raportowanie
    # --------------------------------------------------------------------- #
    def get_portfolio_value(self) -> float:
        """Oblicza bieżącą wartość portfela."""

        return sum(
            self._resolve_share_price(symbol) * quantity
            for symbol, quantity in self.portfolio.items()
        )

    def get_profit_loss(self) -> float:
        """Wylicza zysk/stratę względem przepływów gotówkowych."""

        net_worth = self.balance + self.get_portfolio_value()
        net_cash = self._cash_inflow - self._cash_outflow
        return net_worth - net_cash

    def get_balance(self) -> float:
        return self.balance

    def get_transaction_history(self) -> List[Transaction]:
        return list(self.transactions)

    # --------------------------------------------------------------------- #
    # Metody pomocnicze
    # --------------------------------------------------------------------- #
    def prevent_negative_balance(self, amount: float) -> None:
        """Zachowana dla kompatybilności z wcześniejszym API."""

        if self.balance - amount < 0:
            raise ValueError("Insufficient funds for this operation.")

    def check_shares_available(self, symbol: str, quantity: int) -> bool:
        return self.portfolio.get(symbol, 0) >= quantity

    def _ensure_positive_amount(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Amount must be greater than 0.")

    def _ensure_positive_quantity(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0.")

    def _record_transaction(self, tx_type: str, **payload) -> None:
        tx: Transaction = {"type": tx_type}
        tx.update(payload)
        self.transactions.append(tx)

    def _resolve_share_price(self, symbol: str) -> float:
        price = get_share_price(symbol)
        if price <= 0:
            raise ValueError(f"Unsupported share symbol: {symbol}")
        return price
