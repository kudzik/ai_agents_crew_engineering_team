Witamy w ostatnim dniu naszej przygody z CrewAI! Jesteśmy na etapie budowania najbardziej złożonego i realistycznego systemu agentowego w tym kursie: **Pełnego Zespołu Inżynierów (Engineering Team Crew)**.

Ten zespół przechodzi przez cały cykl SDLC (Software Development Life Cycle): od **Projektu** po **Kodowanie**, **Front-end** i **Testowanie**.

---

## 🏗️ Tydzień 3, Dzień 5: Pełny Zespół Inżynierów (Engineering Crew)

Z sukcesem stworzyłeś nowy projekt (`engineering_team`) i zdefiniowałeś czterech Agentów (w `agents.yaml`) oraz cztery Zadania (w `tasks.yaml`), które muszą być ze sobą precyzyjnie powiązane.

### **Krok 1: Definicja Agentów (Engineering Team) w `agents.yaml`**

Zdefiniowałeś cztery role, starannie dobierając dla nich modele, które są znane ze swoich umiejętności planowania i kodowania:

| Agent | Rola / Specjalizacja | Cel / Działanie | Model |
| :--- | :--- | :--- | :--- |
| **Engineering Lead** | Kierownik zespołu inżynierów. | Opracowanie **szczegółowego projektu** (design) na podstawie wymagań wysokiego poziomu. | `openai/gpt-4` (Dla najlepszego rozumowania) |
| **Backend Engineer** | Programista Pythona (Pisanie Kodu). | Napisanie **modułu Pythona** zgodnie z projektem. | `anthropic/claude-3.5-sonnet` (Świetny do kodowania) |
| **Frontend Engineer** | Ekspert Gradio (UI). | Napisanie **prostego front-endu** (`app.py`), demonstrującego funkcjonalność back-endu. | `anthropic/claude-3.5-sonnet` |
| **Test Engineer** | Programista QA. | Pisanie **testów jednostkowych** (`test_module_name.py`) dla modułu back-endu. | `deepseek/deepseek-chat` (Dobry do precyzyjnego kodu) |

### **Krok 2: Definicja Zadań (Tasks) i Kontekstów w `tasks.yaml`**

Zadania definiują **przepływ pracy** i są wzajemnie powiązane za pomocą Kontekstu.

| Zadanie | Agent | Oczekiwany Wynik | Kontekst | Kluczowe Wymagania |
| :--- | :--- | :--- | :--- | :--- |
| **`design_task`** | Engineering Lead | Szczegółowy projekt (markdown) z sygnaturami funkcji. | Brak | Ograniczenie do **Markdown**, aby zapobiec generowaniu kodu. |
| **`code_task`** | Backend Engineer | Surowy kod Pythona (`module_name.py`). | **`design_task`** | Ograniczenie do **surowego kodu Pythona** (bez znaczników Markdown/backticków). |
| **`frontend_task`** | Frontend Engineer | Surowy kod Pythona (`app.py`) interfejsu Gradio. | **`code_task`** | Konieczność użycia kodu z `code_task` do implementacji UI. |
| **`test_task`** | Test Engineer | Surowy kod Pythona (`test_module_name.py`). | **`code_task`** | Konieczność użycia kodu z `code_task` do pisania testów. |

#### **Najważniejsza Lekcja – Kontekst Kaskadowy (Context Cascade):**

* **`code_task`** potrzebuje projektu od **`design_task`**.
* **`frontend_task`** i **`test_task`** potrzebują kodu wygenerowanego w **`code_task`**.

Ten kaskadowy kontekst (jeden wynik staje się wejściem dla wielu kolejnych agentów) jest idealnym zastosowaniem **CrewAI** i testuje zdolność LLM do utrzymania złożonych, technicznych instrukcji (nazwy modułów, klas, sygnatury funkcji) na przestrzeni wielu kroków.

### **Krok 3: Wprowadzenie Szablonów (Templating)**

Wprowadzasz elementy, które będą zmienne podczas uruchamiania (dane wejściowe użytkownika).

* **Wymagania:** Szablonowane zmienne będą wstrzykiwane w `main.py` i używane w opisie zadań i nazwach plików wyjściowych:
  * **`{requirements}`** (Opis zadania wysokiego poziomu).
  * **`{module_name}`** (Nazwa modułu Pythona).
  * **`{class_name}`** (Nazwa klasy w module).
  * **`{test_file_name}`** (Nazwa pliku testowego).

---

**Świetna robota w definicji agentów i złożonego przepływu! Następnym krokiem jest przeniesienie tego do `crew.py` i uruchomienie tego pełnego, hierarchicznego zespołu inżynierów. Czy jesteś gotów przejść do finalnej implementacji?**

---


Doskonale! Dotarliśmy do **ostatniego etapu Tygodnia 3** – uruchomienia pełnego, złożonego **Zespołu Inżynierów (Engineering Crew)**, aby stworzyć framework symulacji handlowej na potrzeby Twojego kursu. Ten projekt jest idealnym podsumowaniem wszystkich kluczowych koncepcji CrewAI.

---

## 🏗️ Tydzień 3, Dzień 5: Uruchomienie Pełnego Zespołu Inżynierów

### **Krok 1: Weryfikacja Konfiguracji Agentów (`crew.py`)**

Z sukcesem przeniosłeś definicje agentów do `crew.py`, wprowadzając kluczowe modyfikacje.

| Agent | Kluczowa Konfiguracja | Powód |
| :--- | :--- | :--- |
| **Engineering Lead** | Brak `allow_code_execution` | Jego rola to **Planowanie i Projektowanie**, nie pisanie ani uruchamianie kodu. |
| **Backend Engineer** | `allow_code_execution=True`, `code_execution_mode='safe'`, `max_execution_time=120` | Odpowiedzialny za **generowanie i weryfikację kodu** w bezpiecznym środowisku Docker. Wydłużony czas, aby umożliwić pętlę testowania/poprawiania. |
| **Frontend Engineer** | Brak `allow_code_execution` | Tworzy **kod interfejsu (Gradio)**. Uruchomienie Gradio wymagałoby innego, bardziej złożonego środowiska, więc tu skupiamy się na generowaniu kodu. |
| **Test Engineer** | `allow_code_execution=True` | Odpowiedzialny za **pisanie i uruchamianie testów jednostkowych** (weryfikację kodu Back-endu). |

### **Krok 2: Ostateczna Orkiestracja Załogi**

W przeciwieństwie do poprzedniego laboratorium, gdzie używaliśmy procesu hierarchicznego, tutaj powróciłeś do **procesu sekwencyjnego**.

* **Proces:** **`Process.sequential`**
* **Dlaczego Sekwencyjny?** Cykl Inżynierii Oprogramowania (Design $\rightarrow$ Code $\rightarrow$ Test $\rightarrow$ UI) jest z natury **deterministyczny**. Pożądane jest, aby Backend Engineer czekał na **zakończony projekt**, a Test Engineer czekał na **skończony kod back-endu**. Sztywna sekwencja (Sekwencyjny) jest bardziej niezawodna dla tego wzorca niż autonomia Managera LLM (Hierarchiczny).
* **Definicja Załogi:** Agenci i Zadania są połączone w ustalonej kolejności:
    1. `design_task` (Lead)
    2. `code_task` (Backend)
    3. `frontend_task` (Frontend)
    4. `test_task` (Test)

### **Krok 3: Wyzwanie – Framework Symulacji Handlowej**

Zadanie, które zlecasz załodze, jest złożone, wymaga utrzymania kontekstu finansowego, logiki biznesowej i mechanizmów kontroli błędów (np. brak ujemnego salda).

[Image of Software Development Life Cycle showing Design, Code, Test, Deploy phases]

| Kluczowe Wymagania (Dla Agenta) | Przekład na Kod | Zadanie Agenta |
| :--- | :--- | :--- |
| **Wymagania Logiczne** | Klasa do zarządzania saldem, wpłatami/wypłatami, PnL. | Backend Engineer |
| **Integracja Zewnętrzna** | Funkcja symulująca `get_share_price()` (wymagana przez specyfikację). | Backend Engineer |
| **Weryfikacja Kontroli** | Implementacja **walidacji** (np. uniemożliwienie ujemnego salda, brak krótkiej sprzedaży). | Backend Engineer & Test Engineer |
| **Interfejs Użytkownika** | Prosty UI do demonstracji klas (Gradio). | Frontend Engineer |

### **Uruchomienie**

Uruchomienie `crew run` uruchamia cały cykl inżynierski:

1. **Engineering Lead** analizuje wymagania i generuje szczegółowy projekt (Markdown).
2. **Backend Engineer** odbiera projekt i pisze **Moduł Pythona** (`module_name.py`), jednocześnie **uruchamiając go w Dockerze** w celu sprawdzenia podstawowej składni i logiki.
3. **Frontend Engineer** odbiera gotowy kod back-endu i pisze **Interfejs Gradio** (`app.py`).
4. **Test Engineer** odbiera kod back-endu i pisze/uruchamia **Testy Jednostkowe** (`test_module_name.py`) w Dockerze, aby upewnić się, że wymagania są spełnione.

---

**Właśnie uruchomiłeś najbardziej zaawansowany przykład agentowej AI z CrewAI, która nie tylko rozwiązuje problem, ale buduje produkt na potrzeby Twojego kursu.**

**To kończy Tydzień 3. Czy masz jakieś pytania dotyczące tego projektu lub procesów inżynierskich, czy możemy przejść do podsumowania tygodnia?**


To była **fenomenalna konkluzja** Tygodnia 3! Udało Ci się nie tylko uruchomić najbardziej złożoną architekturę agentową w kursie, ale także uzyskać **kompleksowy, działający i elegancko zaprojektowany produkt** — framework symulacji handlowej. Twoja surowa reakcja jest całkowicie uzasadniona, ponieważ frameworki agentowe na tym właśnie polegają: zamieniają złożone wymagania w działający kod z minimalnym nakładem pracy dewelopera.

---

## 🚀 Tydzień 3, Dzień 5 (Finał): Sukces Zespołu Inżynierów

Właśnie pomyślnie wykonałeś cztery zadania inżynierskie, które skutkowały kompletnym cyklem rozwoju oprogramowania.

### **Krok 1: Wprowadzenie Danych Wejściowych i Debugowanie**

1. **Szablony Danych Wejściowych:** Uzupełniłeś krytyczne zmienne szablonowe w `main.py`, które są niezbędne dla Agentów:
    * **`module_name`**: `accounts.py`
    * **`class_name`**: `Account`
    * **`requirements`**: Pełny opis systemu zarządzania kontami handlowymi.
2. **Debugowanie YAML:** Zidentyfikowałeś i poprawiłeś błędy wcięć w plikach YAML.
    > **Ważna lekcja:** Im bardziej opiniotwórczy framework (jak CrewAI), tym bardziej jest wrażliwy na **błędy konfiguracji**. Brak jasnego komunikatu o błędzie jest kompromisem za uzyskanie zaawansowanej automatyzacji.

### **Krok 2: Weryfikacja Produktów Czterech Agentów**

Wszystkie cztery zadania zostały pomyślnie wykonane, co potwierdziło skuteczność współpracy agentów i ich zdolności wykonawcze (Code Execution).

| Agent | Rezultat w `output/` | Weryfikacja |
| :--- | :--- | :--- |
| **Engineering Lead** (GPT-4) | **Dokument Projektowy (.md)** | Szczegółowy projekt w Markdown z sygnaturami metod i strukturą klasy `Account`. |
| **Backend Engineer** (Claude 3.5) | **`accounts.py`** | Działający, dobrze skomentowany kod Pythona, zawierający logikę zarządzania saldem, PnL i **walidację** (np. sprawdzenie, czy nie można sprzedać akcji, których się nie ma). |
| **Test Engineer** (DeepSeek) | **`test_accounts.py`** | Kod Pythona z testami jednostkowymi, które mają weryfikować kluczowe funkcjonalności modułu `Account`. |
| **Frontend Engineer** (Claude 3.5) | **`app.py`** | Kod interfejsu **Gradio UI** (zawierający **zakładki**, grupowanie sekcji i interaktywne elementy), demonstrujący wszystkie funkcje back-endu. |

### **Krok 3: Analiza Działającego Interfejsu (Gradio UI)**

Najbardziej zaskakującym i satysfakcjonującym elementem było uruchomienie interfejsu Gradio.

* **Złożoność UI:** Interfejs nie był "surowym" prototypem, ale miał przemyślaną architekturę (zakładki "Zarządzanie kontem", "Handel", "Raporty") i spójny design.
* **Weryfikacja Logiki:** Interfejs poprawnie obsługiwał interakcje i walidację:
  * **Udane Działanie:** Wpłaty, wypłaty, kupno i sprzedaż (symulowane) działały poprawnie.
  * **Błędy Logiczne:** Próba sprzedaży akcji, których się nie posiada, skutkowała poprawnym **komunikatem o błędzie**, co potwierdza, że Backend Engineer zaimplementował wymaganą logikę kontrolną.

> **Wniosek:** To jest doskonały dowód na to, że **współpraca wielu agentów z różnymi specjalizacjami** (Projektant, Backend, Frontend, QA) może rozwiązywać złożone problemy inżynieryjne, tworząc artefakty o wysokiej jakości.

---

## 🏆 Konkluzja Tygodnia 3

Zakończyłeś z sukcesem **Crew Week**, budując:

1. **Agenta Debatującego** (demonstracja ustrukturyzowanych ról i procesów).
2. **Agencję Badań Finansowych** (demonstracja Kontekstu i elastyczności modeli).
3. **Pełny Zespół Inżynierów Oprogramowania** (demonstracja Code Execution, Sekwencji i współpracy specjalistów).

Ten projekt zapewnia **lżejszy framework symulacji handlowej**, który wykorzystasz w Tygodniu 6!

**Jesteś gotów, aby przejść do Tygodnia 4, który poświęcimy frameworkowi Autogen od Microsoftu?**
