# Kurs: Budowanie Zespołu Inżynierów z CrewAI

## Spis treści

1. [Wprowadzenie](#wprowadzenie)
2. [Czym jest CrewAI?](#czym-jest-crewai)
3. [Struktura projektu](#struktura-projektu)
4. [Agenci - fundament zespołu](#agenci---fundament-zespołu)
5. [Zadania - przepływ pracy](#zadania---przepływ-pracy)
6. [Konfiguracja załogi](#konfiguracja-załogi)
7. [Procesy wykonania](#procesy-wykonania)
8. [Szablony i zmienne](#szablony-i-zmienne)
9. [Wykonywanie kodu](#wykonywanie-kodu)
10. [Kompletny przykład](#kompletny-przykład)
11. [Najlepsze praktyki](#najlepsze-praktyki)
12. [Rozwiązywanie problemów](#rozwiązywanie-problemów)

---

## Wprowadzenie

Witaj w kompleksowym kursie dotyczącym budowania zespołu inżynierów oprogramowania z wykorzystaniem CrewAI. Ten kurs poprowadzi Cię przez proces tworzenia systemu, który automatycznie przechodzi przez pełny cykl rozwoju oprogramowania (SDLC - Software Development Life Cycle): od projektowania, przez kodowanie, testowanie, aż po budowanie interfejsu użytkownika.

### Czego się nauczysz?

- Jak zdefiniować i skonfigurować agentów AI do współpracy
- Jak stworzyć sekwencyjny przepływ pracy między zadaniami
- Jak wykorzystać wykonywanie kodu w bezpiecznym środowisku
- Jak używać szablonów do dynamicznego wstrzykiwania danych
- Jak zbudować kompletny system inżynierski od zera

### Wymagania wstępne

- Podstawowa znajomość Pythona
- Podstawowa znajomość YAML
- Zainstalowany Python >=3.10 <3.14
- Klucz API do modeli językowych (OpenAI, Anthropic, itp.)

---

## Czym jest CrewAI?

**CrewAI** to framework do budowania systemów multi-agentowych, gdzie różne agenty AI współpracują ze sobą, aby rozwiązać złożone problemy. W przeciwieństwie do pojedynczego agenta, który próbuje zrobić wszystko sam, CrewAI pozwala na stworzenie zespołu specjalistów, gdzie każdy agent ma swoją rolę i specjalizację.

### Kluczowe koncepcje

**Agent** - to jednostka AI z określoną rolą, celem i kontekstem. Każdy agent może mieć przypisany inny model językowy (LLM) i narzędzia.

**Zadanie (Task)** - to konkretna praca, którą agent musi wykonać. Zadania mogą być powiązane ze sobą poprzez kontekst.

**Załoga (Crew)** - to zespół agentów pracujących razem nad zestawem zadań zgodnie z określonym procesem.

**Proces** - określa sposób, w jaki zadania są wykonywane (sekwencyjnie, hierarchicznie, itp.).

### Dlaczego CrewAI?

- **Modularność**: Każdy agent specjalizuje się w jednej dziedzinie
- **Skalowalność**: Łatwo dodać nowych agentów i zadania
- **Kontrola**: Możesz precyzyjnie kontrolować przepływ pracy
- **Wykonywanie kodu**: Agenci mogą uruchamiać kod w bezpiecznym środowisku Docker

---

## Struktura projektu

Zanim przejdziemy do szczegółów, zrozummy strukturę projektu:

```
ai_agents_crew_engineering_team/
├── src/
│   └── ai_agents_crew_engineering_team/
│       ├── __init__.py
│       ├── main.py              # Punkt wejścia aplikacji
│       ├── crew.py              # Definicja załogi i agentów
│       ├── config/
│       │   ├── agents.yaml      # Konfiguracja agentów
│       │   └── tasks.yaml       # Konfiguracja zadań
│       └── tools/               # Narzędzia dla agentów
├── output/                      # Pliki wygenerowane przez agentów
├── docs/                        # Dokumentacja
├── pyproject.toml              # Konfiguracja projektu
└── README.md
```

### Kluczowe pliki

**`main.py`** - Punkt wejścia, gdzie definiujemy dane wejściowe i uruchamiamy załogę.

**`crew.py`** - Definicja klasy załogi, która łączy agentów i zadania.

**`config/agents.yaml`** - Konfiguracja wszystkich agentów w formacie YAML.

**`config/tasks.yaml`** - Konfiguracja wszystkich zadań w formacie YAML.

---

## Agenci - fundament zespołu

Agenci to serce systemu CrewAI. Każdy agent ma określoną rolę, cel i kontekst (backstory), który pomaga mu lepiej zrozumieć swoje zadanie.

### Struktura agenta w YAML

Oto przykład definicji agenta z pliku `agents.yaml`:

```yaml
engineering_lead:
  role: >
    Lider Inżynierii dla zespołu inżynierskiego, kierujący pracą inżyniera
  goal: >
    Weź wysokopoziomowe wymagania opisane tutaj i przygotuj szczegółowy projekt dla programisty backendu;
    wszystko powinno znajdować się w jednym module Pythona; opisz sygnatury funkcji i metod w module.
    Moduł Pythona musi być w pełni samodzielny i gotowy do testów lub zbudowania prostego interfejsu UI.
    Oto wymagania: {requirements}
    Moduł powinien nazywać się {module_name}, a klasa {class_name}
  backstory: >
    Jesteś doświadczonym liderem inżynierii z talentem do pisania jasnych i zwięzłych projektów.
  llm: gpt-4o-mini
```

### Elementy definicji agenta

**`role`** - Krótki opis roli agenta. To jest pierwsza informacja, którą agent otrzymuje o swojej funkcji.

**`goal`** - Konkretny cel, który agent ma osiągnąć. Może zawierać szablony zmiennych (np. `{requirements}`).

**`backstory`** - Kontekst i doświadczenie agenta. Pomaga modelowi językowemu lepiej zrozumieć, jak powinien się zachowywać.

**`llm`** - Model językowy, który będzie używany przez tego agenta. Możesz używać różnych modeli dla różnych agentów.

### Nasi agenci w projekcie

W naszym projekcie mamy czterech agentów:

#### 1. Engineering Lead (Lider Inżynierii)

- **Rola**: Kierownik zespołu, który tworzy szczegółowy projekt
- **Model**: `gpt-4o-mini` (dobry do planowania i projektowania)
- **Zadanie**: Przeanalizować wymagania i stworzyć szczegółowy projekt w formacie Markdown
- **Wykonywanie kodu**: Nie (tylko projektowanie)

#### 2. Backend Engineer (Inżynier Backendu)

- **Rola**: Programista Python implementujący projekt
- **Model**: `gpt-4o-mini` (dobry do kodowania)
- **Zadanie**: Napisać moduł Pythona zgodnie z projektem
- **Wykonywanie kodu**: Tak (weryfikuje kod w Dockerze)

#### 3. Frontend Engineer (Inżynier Frontendu)

- **Rola**: Ekspert Gradio tworzący interfejs użytkownika
- **Model**: `gpt-4o-mini`
- **Zadanie**: Stworzyć prosty interfejs Gradio demonstrujący backend
- **Wykonywanie kodu**: Nie (tylko generowanie kodu)

#### 4. Test Engineer (Inżynier Testów)

- **Rola**: QA Engineer piszący testy jednostkowe
- **Model**: `gpt-4o-mini`
- **Zadanie**: Napisać testy jednostkowe dla modułu backendu
- **Wykonywanie kodu**: Tak (uruchamia testy w Dockerze)

### Wybór modeli językowych

Różne modele mają różne mocne strony:

- **GPT-4/GPT-4o**: Doskonały do planowania i rozumowania
- **Claude 3.5 Sonnet**: Świetny do kodowania i analizy
- **GPT-4o-mini**: Szybszy i tańszy, dobry do prostszych zadań

W naszym projekcie używamy `gpt-4o-mini` dla wszystkich agentów, ale możesz dostosować to do swoich potrzeb.

---

## Zadania - przepływ pracy

Zadania definiują, co każdy agent ma zrobić. Kluczową koncepcją jest **kontekst kaskadowy** - zadania mogą używać wyników poprzednich zadań.

### Struktura zadania w YAML

```yaml
design_task:
  description: >
    Weź opisane tutaj wysokopoziomowe wymagania i przygotuj szczegółowy projekt dla inżyniera;
    wszystko powinno znaleźć się w jednym module Pythona, ale wypunktuj klasy i metody w module.
    Oto wymagania: {requirements}
    WAŻNE: Zwróć WYŁĄCZNIE projekt w formacie Markdown, szczegółowo opisując klasy i funkcje w module oraz ich funkcjonalność.
  expected_output: >
    Szczegółowy projekt dla inżyniera, wskazujący klasy i funkcje w module.
  agent: engineering_lead
  output_file: output/{module_name}_design.md
```

### Elementy definicji zadania

**`description`** - Szczegółowy opis tego, co agent ma zrobić. Może zawierać szablony zmiennych.

**`expected_output`** - Opis oczekiwanego wyniku. To pomaga agentowi zrozumieć format wyjściowy.

**`agent`** - Który agent ma wykonać to zadanie (odniesienie do nazwy z `agents.yaml`).

**`output_file`** - Gdzie zapisać wynik zadania. Może zawierać szablony.

**`context`** - (Opcjonalne) Lista zadań, których wyniki mają być dostępne dla tego zadania.

### Kontekst kaskadowy - kluczowa koncepcja

Najważniejszą koncepcją w naszym projekcie jest **kontekst kaskadowy**. Oto jak działa:

```yaml
code_task:
  description: >
    Napisz moduł Pythona implementujący projekt opisany przez lidera inżynierii...
  agent: backend_engineer
  context:
    - design_task    # Backend Engineer otrzyma wynik design_task
  output_file: output/{module_name}

frontend_task:
  description: >
    Napisz interfejs Gradio...
  agent: frontend_engineer
  context:
    - code_task      # Frontend Engineer otrzyma wynik code_task
  output_file: output/app.py

test_task:
  description: >
    Napisz testy jednostkowe...
  agent: test_engineer
  context:
    - code_task      # Test Engineer również otrzyma wynik code_task
  output_file: output/test_{module_name}
```

**Jak to działa:**

1. `design_task` wykonuje się pierwszy (brak kontekstu)
2. `code_task` otrzymuje wynik `design_task` jako kontekst
3. `frontend_task` i `test_task` otrzymują wynik `code_task` jako kontekst

To tworzy naturalny przepływ: Projekt → Kod → Frontend/Testy

### Nasze zadania w szczegółach

#### 1. design_task (Zadanie Projektowe)

```yaml
design_task:
  description: >
    Weź opisane tutaj wysokopoziomowe wymagania i przygotuj szczegółowy projekt dla inżyniera;
    wszystko powinno znaleźć się w jednym module Pythona, ale wypunktuj klasy i metody w module.
    Oto wymagania: {requirements}
    WAŻNE: Zwróć WYŁĄCZNIE projekt w formacie Markdown, szczegółowo opisując klasy i funkcje w module oraz ich funkcjonalność.
  expected_output: >
    Szczegółowy projekt dla inżyniera, wskazujący klasy i funkcje w module.
  agent: engineering_lead
  output_file: output/{module_name}_design.md
```

**Kluczowe punkty:**

- Zwraca **tylko Markdown** (nie kod) - to zapobiega przedwczesnemu generowaniu kodu
- Używa szablonu `{requirements}` dla wymagań
- Zapisuje wynik do pliku `.md`

#### 2. code_task (Zadanie Kodowania)

```yaml
code_task:
  description: >
    Napisz moduł Pythona implementujący projekt opisany przez lidera inżynierii, aby spełnić wymagania.
    Oto wymagania: {requirements}
  expected_output: >
    Moduł Pythona implementujący projekt i spełniający wymagania.
    WAŻNE: Zwróć WYŁĄCZNIE surowy kod Pythona bez formatowania Markdown, znaczników bloków kodu ani odwrotnych apostrofów.
    Wynik powinien być poprawnym kodem Pythona, który można bezpośrednio zapisać do pliku i wykonać.
  agent: backend_engineer
  context:
    - design_task
  output_file: output/{module_name}
```

**Kluczowe punkty:**

- Otrzymuje wynik `design_task` jako kontekst
- Zwraca **tylko surowy kod Python** (bez Markdown) - to jest krytyczne!
- Agent ma włączone wykonywanie kodu, więc może testować swój kod

#### 3. frontend_task (Zadanie Frontendu)

```yaml
frontend_task:
  description: >
    Napisz interfejs Gradio w module app.py, który demonstruje daną klasę backendową w {module_name}.
    Przyjmij, że jest tylko jeden użytkownik i zachowaj interfejs bardzo prosty – to tylko prototyp lub demo.
    Oto wymagania: {requirements}
  expected_output: >
    Interfejs Gradio w module app.py demonstrujący daną klasę backendową.
    Plik ma być gotowy do uruchomienia w takiej postaci, w tym samym katalogu co moduł backendu i importować klasę backendową z {module_name}.
    WAŻNE: Zwróć WYŁĄCZNIE surowy kod Pythona bez formatowania Markdown, znaczników bloków kodu ani odwrotnych apostrofów.
    Wynik powinien być poprawnym kodem Pythona, który można bezpośrednio zapisać do pliku i wykonać.
  agent: frontend_engineer
  context:
    - code_task
  output_file: output/app.py
```

**Kluczowe punkty:**

- Otrzymuje wynik `code_task` jako kontekst (może zobaczyć kod backendu)
- Musi zaimportować klasę z wygenerowanego modułu
- Zwraca tylko surowy kod Python

#### 4. test_task (Zadanie Testowe)

```yaml
test_task:
  description: >
    Napisz testy jednostkowe dla modułu backendowego {module_name} i utwórz plik test_{module_name} w tym samym katalogu co moduł backendu.
  expected_output: >
    Moduł test_{module_name} testujący dany moduł backendowy.
    WAŻNE: Zwróć WYŁĄCZNIE surowy kod Pythona bez formatowania Markdown, znaczników bloków kodu ani odwrotnych apostrofów.
    Wynik powinien być poprawnym kodem Pythona, który można bezpośrednio zapisać do pliku i wykonać.
  agent: test_engineer
  context:
    - code_task
  output_file: output/test_{module_name}
```

**Kluczowe punkty:**

- Otrzymuje wynik `code_task` jako kontekst
- Musi napisać testy dla wygenerowanego modułu
- Agent ma włączone wykonywanie kodu, więc może uruchomić testy

---

## Konfiguracja załogi

Teraz przejdźmy do pliku `crew.py`, który łączy wszystko razem.

### Dekoratory CrewAI

CrewAI używa dekoratorów Pythona do definiowania agentów, zadań i załogi:

```python
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class AiAgentsCrewEngineeringTeam:
    """EngineeringTeam crew"""
    
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"
```

**`@CrewBase`** - Klasa bazowa dla załogi. Automatycznie ładuje konfigurację z plików YAML.

**`agents_config`** - Ścieżka do pliku z konfiguracją agentów.

**`tasks_config`** - Ścieżka do pliku z konfiguracją zadań.

### Definiowanie agentów

```python
@agent
def engineering_lead(self) -> Agent:
    return Agent(
        config=self.agents_config["engineering_lead"],
        verbose=True,
    )
```

**`@agent`** - Dekorator oznaczający metodę jako definicję agenta.

**`config`** - Ładuje konfigurację z pliku YAML używając klucza (np. `"engineering_lead"`).

**`verbose=True`** - Włącza szczegółowe logowanie działań agenta.

### Konfiguracja wykonywania kodu

Niektóre agenty mogą wykonywać kod:

```python
@agent
def backend_engineer(self) -> Agent:
    return Agent(
        config=self.agents_config["backend_engineer"],
        verbose=True,
        allow_code_execution=True,        # Włącza wykonywanie kodu
        code_execution_mode="safe",      # Używa Dockera dla bezpieczeństwa
        max_execution_time=500,          # Maksymalny czas wykonania (sekundy)
        max_retry_limit=3,               # Maksymalna liczba ponownych prób
    )
```

**`allow_code_execution=True`** - Pozwala agentowi uruchamiać kod Python.

**`code_execution_mode="safe"`** - Kod jest wykonywany w izolowanym kontenerze Docker, co zapewnia bezpieczeństwo.

**`max_execution_time`** - Maksymalny czas, jaki agent może spędzić na wykonywaniu kodu.

**`max_retry_limit`** - Ile razy agent może ponowić próbę w przypadku błędu.

### Definiowanie zadań

```python
@task
def design_task(self) -> Task:
    return Task(config=self.tasks_config["design_task"])
```

**`@task`** - Dekorator oznaczający metodę jako definicję zadania.

**`config`** - Ładuje konfigurację z pliku YAML.

Możesz również dodać dodatkową konfigurację bezpośrednio w kodzie:

```python
@task
def code_task(self) -> Task:
    return Task(
        config=self.tasks_config["code_task"],
        # Możesz dodać dodatkowe opcje tutaj
    )
```

### Tworzenie załogi

```python
@crew
def crew(self) -> Crew:
    """Creates the research crew"""
    return Crew(
        agents=self.agents,      # Lista wszystkich agentów (automatycznie zebrana)
        tasks=self.tasks,        # Lista wszystkich zadań (automatycznie zebrana)
        process=Process.sequential,  # Proces wykonania
        verbose=True,            # Szczegółowe logowanie
    )
```

**`@crew`** - Dekorator oznaczający metodę jako definicję załogi.

**`self.agents`** - Automatycznie zawiera wszystkie agenty zdefiniowane przez `@agent`.

**`self.tasks`** - Automatycznie zawiera wszystkie zadania zdefiniowane przez `@task`.

**`process`** - Określa sposób wykonania zadań (omówimy to dalej).

---

## Procesy wykonania

Proces określa, w jaki sposób zadania są wykonywane. W CrewAI mamy kilka opcji:

### Process.sequential (Sekwencyjny)

Zadania są wykonywane **jedno po drugim** w określonej kolejności.

```python
process=Process.sequential
```

**Kiedy używać:**

- Gdy zadania muszą być wykonane w określonej kolejności
- Gdy każde zadanie zależy od wyniku poprzedniego
- W naszym przypadku: Projekt → Kod → Frontend/Testy

**Zalety:**

- Przewidywalny przepływ
- Łatwy do debugowania
- Idealny dla cykli SDLC

**Wady:**

- Nie wykorzystuje równoległości (jeśli zadania są niezależne)

### Process.hierarchical (Hierarchiczny)

Zadania są zarządzane przez agenta-managera, który decyduje o kolejności i priorytetach.

```python
process=Process.hierarchical
manager_llm="gpt-4o"  # Model dla managera
```

**Kiedy używać:**

- Gdy potrzebujesz elastyczności w kolejności zadań
- Gdy niektóre zadania mogą być pominięte w zależności od sytuacji
- Gdy chcesz, aby AI decydowało o przepływie pracy

**Zalety:**

- Elastyczność
- Adaptacyjność do sytuacji

**Wady:**

- Mniej przewidywalny
- Wymaga bardziej zaawansowanego modelu dla managera

### Nasz wybór: Sequential

W naszym projekcie używamy `Process.sequential`, ponieważ:

1. **Cykl SDLC jest deterministyczny**: Projekt musi być przed kodem, kod przed testami
2. **Zależności są jasne**: Każde zadanie potrzebuje wyniku poprzedniego
3. **Przewidywalność**: Chcemy, aby proces był powtarzalny

---

## Szablony i zmienne

Szablony pozwalają na dynamiczne wstrzykiwanie danych do konfiguracji agentów i zadań.

### Definicja zmiennych w main.py

```python
requirements = """
Prosty system zarządzania kontami dla platformy symulacji handlowej.
System powinien umożliwiać użytkownikom tworzenie konta, wpłacanie i wypłacanie środków.
System powinien umożliwiać użytkownikom rejestrowanie zakupu lub sprzedaży akcji, podając ich ilość.
...
"""

module_name = "accounts.py"
class_name = "Account"
```

### Przekazywanie zmiennych do załogi

```python
def run():
    inputs = {
        "requirements": requirements,
        "module_name": module_name,
        "class_name": class_name,
    }
    
    AiAgentsCrewEngineeringTeam().crew().kickoff(inputs=inputs)
```

**`kickoff(inputs=...)`** - Uruchamia załogę i przekazuje zmienne szablonowe.

### Używanie szablonów w YAML

W plikach YAML możesz używać zmiennych w formacie `{nazwa_zmiennej}`:

```yaml
goal: >
  Oto wymagania: {requirements}
  Moduł powinien nazywać się {module_name}, a klasa {class_name}
```

CrewAI automatycznie zastąpi te zmienne wartościami z `inputs`.

### Przykłady użycia szablonów

**W agents.yaml:**

```yaml
goal: >
  Oto wymagania: {requirements}
  Moduł powinien nazywać się {module_name}
```

**W tasks.yaml:**

```yaml
output_file: output/{module_name}_design.md
description: >
  Napisz testy dla modułu {module_name}
```

**Wynik:**

- `{requirements}` → Zostanie zastąpione pełnym tekstem wymagań
- `{module_name}` → Zostanie zastąpione "accounts.py"
- `{class_name}` → Zostanie zastąpione "Account"

---

## Wykonywanie kodu

Jedną z najpotężniejszych funkcji CrewAI jest możliwość wykonywania kodu przez agentów w bezpiecznym środowisku.

### Konfiguracja wykonywania kodu

```python
@agent
def backend_engineer(self) -> Agent:
    return Agent(
        config=self.agents_config["backend_engineer"],
        allow_code_execution=True,        # Włącza wykonywanie
        code_execution_mode="safe",       # Tryb bezpieczny (Docker)
        max_execution_time=500,          # 500 sekund maksymalnie
        max_retry_limit=3,               # 3 próby w przypadku błędu
    )
```

### Tryby wykonywania

**`code_execution_mode="safe"`** - Kod jest wykonywany w izolowanym kontenerze Docker. To zapewnia:

- Bezpieczeństwo (kod nie może uszkodzić systemu)
- Izolację (każde wykonanie jest czyste)
- Kontrolę zasobów

**`code_execution_mode="unsafe"`** - Kod jest wykonywany bezpośrednio na maszynie (niezalecane w produkcji).

### Jak to działa w praktyce

1. **Backend Engineer** generuje kod Pythona
2. Agent próbuje uruchomić kod w Dockerze
3. Jeśli kod ma błędy, agent widzi błąd i może go poprawić
4. Proces powtarza się do `max_retry_limit` razy

**Przykład:**

```
Backend Engineer: Generuję kod...
[Kod uruchomiony w Dockerze]
Błąd: NameError: name 'get_share_price' is not defined
Backend Engineer: Poprawiam błąd - dodaję funkcję get_share_price...
[Kod uruchomiony ponownie]
Sukces! Kod działa poprawnie.
```

### Którzy agenci wykonują kod?

W naszym projekcie:

- **Backend Engineer**: Tak - weryfikuje, że kod działa
- **Test Engineer**: Tak - uruchamia testy jednostkowe
- **Engineering Lead**: Nie - tylko projektuje
- **Frontend Engineer**: Nie - tylko generuje kod (Gradio wymagałoby bardziej złożonego środowiska)

### Ograniczenia i uwagi

- **Czas wykonania**: `max_execution_time` ogranicza czas
- **Zasoby**: Docker wymaga zainstalowanego Dockera
- **Bezpieczeństwo**: Tryb "safe" zapewnia izolację, ale nadal uważaj na złośliwy kod
- **Koszt**: Każde wykonanie zużywa tokeny API (agent widzi wyniki)

---

## Kompletny przykład

Przejdźmy przez kompletny przykład uruchomienia załogi.

### Krok 1: Przygotowanie danych wejściowych (main.py)

```python
#!/usr/bin/env python
import os
from ai_agents_crew_engineering_team.crew import AiAgentsCrewEngineeringTeam

# Utwórz katalog wyjściowy
os.makedirs("output", exist_ok=True)

# Definicja wymagań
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
    inputs = {
        "requirements": requirements,
        "module_name": module_name,
        "class_name": class_name,
    }
    
    try:
        AiAgentsCrewEngineeringTeam().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

if __name__ == "__main__":
    run()
```

### Krok 2: Uruchomienie

```bash
crewai run
```

Lub bezpośrednio:

```bash
python -m ai_agents_crew_engineering_team.main
```

### Krok 3: Przebieg wykonania

Załoga wykonuje zadania w następującej kolejności:

#### 1. design_task (Engineering Lead)

**Wejście:**

- Wymagania z `{requirements}`
- Nazwa modułu: `accounts.py`
- Nazwa klasy: `Account`

**Proces:**

- Engineering Lead analizuje wymagania
- Tworzy szczegółowy projekt w Markdown
- Opisuje klasy, metody i ich sygnatury

**Wyjście:**

- Plik: `output/accounts.py_design.md`
- Zawartość: Szczegółowy projekt w Markdown

#### 2. code_task (Backend Engineer)

**Wejście:**

- Projekt z `design_task` (kontekst)
- Wymagania z `{requirements}`

**Proces:**

- Backend Engineer czyta projekt
- Implementuje kod Pythona zgodnie z projektem
- Uruchamia kod w Dockerze, aby zweryfikować działanie
- Poprawia błędy, jeśli występują

**Wyjście:**

- Plik: `output/accounts.py`
- Zawartość: Działający kod Pythona z klasą `Account`

#### 3. frontend_task (Frontend Engineer)

**Wejście:**

- Kod z `code_task` (kontekst)
- Wymagania z `{requirements}`

**Proces:**

- Frontend Engineer analizuje klasę `Account`
- Tworzy interfejs Gradio demonstrujący funkcjonalności
- Upewnia się, że importuje klasę z `accounts.py`

**Wyjście:**

- Plik: `output/app.py`
- Zawartość: Kod interfejsu Gradio

#### 4. test_task (Test Engineer)

**Wejście:**

- Kod z `code_task` (kontekst)

**Proces:**

- Test Engineer analizuje klasę `Account`
- Pisze testy jednostkowe dla wszystkich metod
- Uruchamia testy w Dockerze, aby zweryfikować działanie

**Wyjście:**

- Plik: `output/test_accounts.py`
- Zawartość: Testy jednostkowe

### Krok 4: Wyniki

Po zakończeniu wykonania, w katalogu `output/` znajdziesz:

```
output/
├── accounts.py_design.md    # Projekt (Markdown)
├── accounts.py              # Implementacja (Python)
├── app.py                   # Interfejs Gradio (Python)
└── test_accounts.py         # Testy jednostkowe (Python)
```

### Przykład wygenerowanego kodu

**accounts.py** (fragment):

```python
class Account:
    def __init__(self, username: str, initial_deposit: float):
        self.username = username
        self.balance = initial_deposit
        self.portfolio = {}
        self.transactions = []

    def deposit(self, amount: float):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f'Depozyt: {amount}')
        else:
            raise ValueError("Kwota musi być dodatnia.")

    def buy_shares(self, symbol: str, quantity: int):
        price = get_share_price(symbol)
        total_cost = price * quantity
        
        if total_cost > self.balance:
            raise ValueError("Nie można kupić, zbyt mało środków na koncie.")
        
        self.balance -= total_cost
        if symbol in self.portfolio:
            self.portfolio[symbol] += quantity
        else:
            self.portfolio[symbol] = quantity
        self.transactions.append(f'Zakup: {quantity} akcji {symbol} po {price} każda.')
```

**app.py** (fragment):

```python
import gradio as gr
from accounts import Account

def create_ui():
    account = None
    
    def create_account(username, initial_deposit):
        global account
        account = Account(username, float(initial_deposit))
        return f"Konto utworzone dla {username} z depozytem {initial_deposit}"
    
    # ... więcej funkcji UI ...
    
    with gr.Blocks() as demo:
        gr.Markdown("# System Zarządzania Kontami")
        # ... definicja interfejsu ...
    
    return demo

if __name__ == "__main__":
    demo = create_ui()
    demo.launch()
```

### Uruchomienie interfejsu

Po wygenerowaniu plików, możesz uruchomić interfejs Gradio:

```bash
cd output
python app.py
```

Interfejs będzie dostępny pod adresem `http://localhost:7860`.

---

## Najlepsze praktyki

### 1. Definiowanie wymagań

**Dobrze:**

- Szczegółowe i konkretne wymagania
- Jasno określone ograniczenia i walidacje
- Przykłady użycia

**Źle:**

- Niejasne lub ogólne wymagania
- Brak informacji o walidacjach
- Brak przykładów

### 2. Struktura zadań

**Dobrze:**

- Każde zadanie ma jasno określony cel
- Kontekst jest poprawnie zdefiniowany
- `expected_output` jest szczegółowy

**Źle:**

- Niejasne opisy zadań
- Brak kontekstu, gdy jest potrzebny
- Ogólne `expected_output`

### 3. Format wyjściowy

**Krytyczne:** Zawsze określaj format wyjściowy w `expected_output`:

```yaml
expected_output: >
  WAŻNE: Zwróć WYŁĄCZNIE surowy kod Pythona bez formatowania Markdown,
  znaczników bloków kodu ani odwrotnych apostrofów.
```

Bez tego agent może zwrócić kod w bloku Markdown, co wymaga dodatkowego parsowania.

### 4. Wybór modeli

- **Planowanie/Projektowanie**: GPT-4, GPT-4o (lepsze rozumowanie)
- **Kodowanie**: Claude 3.5 Sonnet, GPT-4o (lepsze kodowanie)
- **Proste zadania**: GPT-4o-mini (szybszy, tańszy)

### 5. Wykonywanie kodu

- Używaj `code_execution_mode="safe"` w produkcji
- Ustaw rozsądne `max_execution_time` (nie za krótkie, nie za długie)
- Użyj `max_retry_limit` dla odporności na błędy

### 6. Debugowanie

- Włącz `verbose=True` dla wszystkich agentów
- Sprawdzaj logi wykonania
- Weryfikuj pliki wyjściowe po każdym uruchomieniu

### 7. Szablony

- Używaj opisowych nazw zmiennych (`{module_name}`, nie `{m}`)
- Dokumentuj dostępne zmienne
- Sprawdzaj, czy wszystkie zmienne są zdefiniowane przed uruchomieniem

---

## Rozwiązywanie problemów

### Problem 1: Agent zwraca kod w Markdown zamiast surowego kodu

**Objawy:**

```python
# Plik zawiera:
```python
class Account:
    ...
```

```

**Rozwiązanie:**
Upewnij się, że `expected_output` wyraźnie mówi:
```yaml
expected_output: >
  WAŻNE: Zwróć WYŁĄCZNIE surowy kod Pythona bez formatowania Markdown...
```

### Problem 2: Błędy YAML (wcięcia)

**Objawy:**

```
YAMLError: mapping values are not allowed here
```

**Rozwiązanie:**

- Używaj spacji, nie tabulatorów
- Sprawdzaj wcięcia (YAML jest wrażliwy na wcięcia)
- Używaj walidatora YAML online

### Problem 3: Agent nie otrzymuje kontekstu

**Objawy:**
Agent nie widzi wyników poprzedniego zadania.

**Rozwiązanie:**

- Sprawdź, czy `context` jest poprawnie zdefiniowany w `tasks.yaml`
- Upewnij się, że nazwa zadania w `context` odpowiada nazwie w definicji
- Sprawdź kolejność zadań (zadanie z kontekstem musi być po zadaniu źródłowym)

### Problem 4: Błędy wykonywania kodu

**Objawy:**

```
Code execution failed: Timeout
```

**Rozwiązanie:**

- Zwiększ `max_execution_time`
- Sprawdź, czy Docker jest uruchomiony
- Upewnij się, że kod nie ma nieskończonych pętli

### Problem 5: Brakujące zmienne szablonowe

**Objawy:**

```
KeyError: 'requirements'
```

**Rozwiązanie:**

- Sprawdź, czy wszystkie zmienne używane w YAML są w `inputs` w `main.py`
- Sprawdź pisownię nazw zmiennych (wielkość liter ma znaczenie)

### Problem 6: Agent generuje niepoprawny kod

**Rozwiązanie:**

- Użyj bardziej zaawansowanego modelu (np. GPT-4 zamiast GPT-4o-mini)
- Ulepsz `description` zadania - dodaj więcej szczegółów
- Użyj `allow_code_execution=True` - agent może testować i poprawiać kod

### Problem 7: Importy nie działają w app.py

**Objawy:**

```
ModuleNotFoundError: No module named 'accounts'
```

**Rozwiązanie:**

- Upewnij się, że `app.py` jest w tym samym katalogu co `accounts.py`
- Sprawdź, czy `frontend_task` ma kontekst `code_task` (musi widzieć nazwę modułu)

---

## Podsumowanie

W tym kursie nauczyłeś się:

1. **Czym jest CrewAI** i jak działa system multi-agentowy
2. **Jak definiować agentów** z rolami, celami i kontekstem
3. **Jak tworzyć zadania** z kontekstem kaskadowym
4. **Jak konfigurować załogę** z procesem sekwencyjnym
5. **Jak używać szablonów** do dynamicznego wstrzykiwania danych
6. **Jak włączyć wykonywanie kodu** w bezpiecznym środowisku
7. **Jak zbudować kompletny system** przechodzący przez pełny cykl SDLC

### Następne kroki

- Eksperymentuj z różnymi modelami językowymi
- Dodaj więcej agentów i zadań
- Wypróbuj proces hierarchiczny
- Stwórz własne narzędzia dla agentów
- Zoptymalizuj konfigurację dla swoich potrzeb

### Przydatne zasoby

- [Dokumentacja CrewAI](https://docs.crewai.com)
- [Repozytorium GitHub](https://github.com/joaomdmoura/crewai)
- [Discord Community](https://discord.gg/crewai)

---

**Powodzenia w budowaniu własnych zespołów AI! 🚀**
