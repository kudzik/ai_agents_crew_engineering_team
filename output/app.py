import gradio as gr
from accounts import Account

# Global stan aplikacji – dla prostoty przechowujemy jedno konto.
account: Account | None = None


def create_account(username: str, initial_deposit: float) -> str:
    global account
    try:
        account = Account(username or "User", initial_deposit=initial_deposit or 0.0)
        return f"Konto utworzone dla {account.username}. Bieżące saldo: {account.get_balance():.2f}."
    except ValueError as exc:
        return str(exc)


def _ensure_account() -> Account:
    if account is None:
        raise ValueError("Najpierw utwórz konto.")
    return account


def deposit(amount: float) -> str:
    try:
        new_balance = _ensure_account().deposit(amount)
        return f"Wpłacono {amount:.2f}. Nowe saldo: {new_balance:.2f}."
    except ValueError as exc:
        return str(exc)


def withdraw(amount: float) -> str:
    try:
        new_balance = _ensure_account().withdraw(amount)
        return f"Wypłacono {amount:.2f}. Nowe saldo: {new_balance:.2f}."
    except ValueError as exc:
        return str(exc)


def buy_shares(symbol: str, quantity: int) -> str:
    try:
        return _ensure_account().buy_shares(symbol.upper(), int(quantity))
    except ValueError as exc:
        return str(exc)


def sell_shares(symbol: str, quantity: int) -> str:
    try:
        return _ensure_account().sell_shares(symbol.upper(), int(quantity))
    except ValueError as exc:
        return str(exc)


def portfolio_value() -> str:
    acct = _ensure_account()
    return f"Wartość portfela: {acct.get_portfolio_value():.2f}."


def profit_loss() -> str:
    acct = _ensure_account()
    return f"Zysk/Strata: {acct.get_profit_loss():.2f}."


def current_balance() -> str:
    acct = _ensure_account()
    return f"Bieżące saldo: {acct.get_balance():.2f}."


def transaction_history():
    acct = _ensure_account()
    history = acct.get_transaction_history()
    if not history:
        return "Brak transakcji."
    return "\n".join(str(item) for item in history)


with gr.Blocks() as demo:
    gr.Markdown("## System zarządzania kontem handlowym")

    with gr.Row():
        username = gr.Textbox(label="Nazwa użytkownika", value="Użytkownik")
        initial = gr.Number(label="Depozyt początkowy", value=0.0)
        create_button = gr.Button("Utwórz / Resetuj konto")
    create_button.click(
        create_account,
        inputs=[username, initial],
        outputs=gr.Textbox(label="Status konta"),
    )

    with gr.Row():
        deposit_amount = gr.Number(label="Kwota wpłaty")
        withdraw_amount = gr.Number(label="Kwota wypłaty")
    gr.Button("Wpłać").click(
        deposit, inputs=deposit_amount, outputs=gr.Textbox(label="Wynik wpłaty")
    )
    gr.Button("Wypłać").click(
        withdraw, inputs=withdraw_amount, outputs=gr.Textbox(label="Wynik wypłaty")
    )

    with gr.Row():
        symbol = gr.Textbox(label="Symbol akcji (AAPL, TSLA, GOOGL)")
        quantity = gr.Number(label="Ilość", value=1)
    gr.Button("Kup akcje").click(
        buy_shares, inputs=[symbol, quantity], outputs=gr.Textbox(label="Wynik zakupu")
    )
    gr.Button("Sprzedaj akcje").click(
        sell_shares,
        inputs=[symbol, quantity],
        outputs=gr.Textbox(label="Wynik sprzedaży"),
    )

    gr.Button("Sprawdź wartość portfela").click(
        portfolio_value, outputs=gr.Textbox(label="Portfel")
    )
    gr.Button("Sprawdź zysk/stratę").click(
        profit_loss, outputs=gr.Textbox(label="Zysk/Strata")
    )
    gr.Button("Sprawdź saldo").click(current_balance, outputs=gr.Textbox(label="Saldo"))
    gr.Button("Historia transakcji").click(
        transaction_history, outputs=gr.Textbox(label="Historia")
    )


if __name__ == "__main__":
    demo.launch()
