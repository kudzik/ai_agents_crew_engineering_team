import unittest
from unittest.mock import patch

from accounts import Account


class TestAccount(unittest.TestCase):
    def setUp(self) -> None:
        self.account = Account("test_user", initial_deposit=1000.0)

    def test_initial_state_includes_optional_deposit(self):
        account = Account("alice", initial_deposit=200)
        self.assertEqual(account.get_balance(), 200.0)
        history = account.get_transaction_history()
        self.assertEqual(history[0]["type"], "deposit")
        self.assertEqual(history[0]["amount"], 200)

    def test_deposit_and_withdraw(self):
        self.account.deposit(250)
        self.assertEqual(self.account.get_balance(), 1250.0)
        with self.assertRaises(ValueError):
            self.account.deposit(-10)

        self.account.withdraw(300)
        self.assertEqual(self.account.get_balance(), 950.0)
        with self.assertRaises(ValueError):
            self.account.withdraw(0)
        with self.assertRaises(ValueError):
            self.account.withdraw(5000)

    def test_buy_shares_updates_balance_and_portfolio(self):
        result = self.account.buy_shares("AAPL", 4)
        self.assertEqual(result, "Shares purchased successfully.")
        self.assertEqual(self.account.portfolio["AAPL"], 4)
        self.assertEqual(self.account.get_balance(), 1000 - 4 * 150)
        with self.assertRaises(ValueError):
            self.account.buy_shares("AAPL", 0)
        with self.assertRaises(ValueError):
            self.account.buy_shares("XYZ", 1)

    def test_buy_shares_requires_sufficient_funds(self):
        with self.assertRaises(ValueError):
            self.account.buy_shares("GOOGL", 1)  # koszt 2800 > saldo

    def test_sell_shares_validations(self):
        self.account.buy_shares("AAPL", 5)
        self.account.sell_shares("AAPL", 3)
        self.assertEqual(self.account.portfolio["AAPL"], 2)
        self.assertAlmostEqual(self.account.get_balance(), 1000 - 5 * 150 + 3 * 150)
        with self.assertRaises(ValueError):
            self.account.sell_shares("AAPL", 0)
        with self.assertRaises(ValueError):
            self.account.sell_shares("AAPL", 5)

    def test_portfolio_value_uses_latest_prices(self):
        self.account.buy_shares("AAPL", 2)
        self.account.buy_shares("TSLA", 1)
        self.assertEqual(self.account.get_portfolio_value(), 2 * 150 + 700)

    def test_profit_loss_reflects_price_changes(self):
        self.account.buy_shares("AAPL", 2)
        # Symulacja zmiany ceny dzięki patchowaniu funkcji get_share_price
        with patch("accounts.get_share_price", return_value=200.0):
            profit_loss = self.account.get_profit_loss()
        expected_net_worth = self.account.get_balance() + 2 * 200
        expected_profit_loss = expected_net_worth - (self.account._cash_inflow - self.account._cash_outflow)
        self.assertEqual(profit_loss, expected_profit_loss)

    def test_transaction_history(self):
        self.account.deposit(100)
        self.account.withdraw(50)
        history = self.account.get_transaction_history()
        self.assertEqual(len(history), 3)  # initial deposit + 2 operacje
        self.assertEqual(history[-1]["type"], "withdraw")


if __name__ == "__main__":
    unittest.main()