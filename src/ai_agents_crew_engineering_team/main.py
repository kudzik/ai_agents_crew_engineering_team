#!/usr/bin/env python
import os
import warnings

from ai_agents_crew_engineering_team.crew import AiAgentsCrewEngineeringTeam

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Create output directory if it doesn't exist
os.makedirs("output", exist_ok=True)

requirements = """
Prosty system zarządzania kontami dla platformy symulacji handlowej.
System powinien umożliwiać użytkownikom tworzenie konta, wpłacanie i wypłacanie środków.
System powinien umożliwiać użytkownikom rejestrowanie zakupu lub sprzedaży akcji, podając ich ilość.
System powinien obliczać całkowitą wartość portfela użytkownika oraz zysk lub stratę z początkowego depozytu.
System powinien być w stanie raportować stan posiadania użytkownika w dowolnym momencie.
System powinien być w stanie raportować zysk lub stratę użytkownika w dowolnym momencie.
System powinien być w stanie wyświetlać listę transakcji dokonanych przez użytkownika w danym czasie.
System powinien zapobiegać wypłacie środków przez użytkownika, która spowodowałaby ujemne saldo,
kupieniu większej liczby akcji, niż jest w stanie kupić, lub sprzedaży akcji, których nie posiada.
System ma dostęp do funkcji get_share_price(symbol), która zwraca aktualną cenę akcji, i zawiera implementację testową, która zwraca stałe ceny dla AAPL, TSLA i GOOGL.
"""
module_name = "accounts.py"
class_name = "Account"


def run():
    """
    Run the crew.
    """
    inputs = {
        "requirements": requirements,
        "module_name": module_name,
        "class_name": class_name,
    }

    try:
        AiAgentsCrewEngineeringTeam().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")
