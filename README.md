# Simple List Visualizer

## Opis

**Simple List Visualizer** to aplikacja desktopowa w Pythonie do interaktywnej wizualizacji list powiązanych, kolejki FIFO i stosu LIFO. Pozwala wybrać strukturę, wykonywać operacje na liczbach całkowitych i na bieżąco obserwować zmiany węzłów oraz wskaźników na kanwie. Stan struktury i wynik ostatniej operacji są prezentowane w pasku statusu.

## Uruchomienie

Wymagane jest narzędzie [uv](https://docs.astral.sh/uv/).

```bash
# instalacja zależności
uv sync

# uruchomienie aplikacji
uv run list-app
```

Po uruchomieniu otworzy się okno aplikacji zatytułowane **Simple List Visualizer**.

## Wymagania

| Wymaganie | Wersja / uwagi |
|---|---|
| Python | >= 3.12 |
| uv | dowolna aktualna wersja |
| imgui-bundle | >= 1.93.101 (instalowany przez `uv sync`) |
| System operacyjny | Windows, Linux lub macOS |
| Grafika | sterowniki obsługujące OpenGL |

Projekt nie wymaga ręcznej instalacji `imgui-bundle` — zależność jest zdefiniowana w `pyproject.toml` i zostanie zainstalowana przez `uv`.

## Wykorzystanie AI w projekcie
**Zakres wykorzystania:** AI zostało wykorzystane do wygenerowania kodu odpowiadającego za rysowanie grafu, readme, oraz unit testów.

## Testy

Testy korzystają wyłącznie z publicznego API klas — nie sprawdzają pól wewnętrznych, takich jak `head`, `tail` czy `_size`.

Uruchomienie wszystkich testów:

```bash
uv run python -m unittest discover -s tests -t . -v
```

Uruchomienie wybranego pliku testów:

```bash
uv run python -m unittest tests.lists.test_stack_lifo -v
```

### Opis wybranych testów

1. **`test_stack_is_lifo`** — `tests/lists/test_stack_lifo.py`
   Test odkłada na stos wartości `3`, `4`, `7`, a następnie zdejmuje je w kolejności `7`, `4`, `3`. Sprawdza też, że kolejne `pop()` na pustym stosie zwraca `None`. Weryfikuje zachowanie LIFO (*Last In, First Out*).

2. **`test_queue_is_fifo`** — `tests/lists/test_queue_fifo.py`
   Test dodaje do kolejki wartości `3`, `4`, `7`, sprawdza, że `peek()` zwraca `3`, a następnie pobiera elementy w kolejności `3`, `4`, `7`. Na końcu potwierdza, że pusta kolejka zwraca `None`. Weryfikuje zachowanie FIFO (*First In, First Out*).

3. **`test_remove_value_at_head_middle_and_tail`** — `tests/lists/list_contract.py`
   Test wspólny dla list powiązanych. Wypełnia listę wartościami `3`, `4`, `7`, `9`, a następnie usuwa element z początku, środka i końca listy. Po każdej operacji sprawdza zawartość listy oraz liczbę elementów. Wykrywa błędy w aktualizacji wskaźników `head` i `tail`.

4. **`test_peek_does_not_remove`** — `tests/lists/test_queue_fifo.py`
   Test dodaje do kolejki `3` i `4`, dwukrotnie wywołuje `peek()` i sprawdza, że za każdym razem zwracana jest wartość `3`. Następnie potwierdza, że `dequeue()` usuwa `3`, a kolejny `peek()` zwraca `4`. Weryfikuje, że podglądanie kolejki nie modyfikuje jej zawartości.

5. **`test_reuse_after_becoming_empty`** — `tests/lists/test_stack_lifo.py`, `tests/lists/test_queue_fifo.py` oraz `tests/lists/list_contract.py`
   Testy sprawdzają, że po całkowitym opróżnieniu struktury można jej ponownie użyć — dodanie nowych elementów działa poprawnie, a rozmiar i zawartość są aktualizowane.

Testy list powiązanych są współdzielone przez klasy `TestSinglyLinkedList`, `TestDoublyLinkedList`, `TestCircularSinglyLinkedList` i `TestCircularDoublyLinkedList` dzięki dziedziczeniu z `ListContractTests`.
