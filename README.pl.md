# KRDF MCP

[English version](README.md) · [Dane dla AI](https://krdf.pl/dane-dla-ai) · [REST API](https://krdf.pl/api) · [Narzędzia MCP](docs/tools.md)

KRDF udostępnia asystentowi AI dane rejestrowe i finansowe polskich firm. Wyszukaj spółkę po KRS, NIP lub REGON, sprawdź jej sprawozdania i powiązania, porównaj ją z podobnymi firmami lub zbuduj listę podmiotów według kryteriów biznesowych.

Serwer MCP działa pod adresem `https://mcp.krdf.pl/mcp` i udostępnia dane w trybie odczytu. Połączenie wykorzystuje Streamable HTTP oraz logowanie do KRDF przez OAuth z PKCE. Pełny dostęp do danych zapewnia KRDF Premium lub stanowisko z uprawnieniami w planie Team.

## Szybki start

### Cursor

Otwórz plik `~/.cursor/mcp.json` lub utwórz plik `.cursor/mcp.json` w projekcie. Dodaj wpis `krdf` do sekcji `mcpServers` obok istniejących wpisów.

```json
{
  "mcpServers": {
    "krdf": {
      "url": "https://mcp.krdf.pl/mcp"
    }
  }
}
```

Otwórz ustawienia MCP, połącz `krdf` i autoryzuj dostęp w przeglądarce. Wypróbuj jedno z poniższych pytań w trybie Agent.

### Claude Code

Wybierz jeden sposób połączenia. Aby połączyć się bezpośrednio, uruchom poniższe polecenie w katalogu projektu. Następnie otwórz Claude Code, wpisz `/mcp`, wybierz `krdf` i dokończ logowanie w przeglądarce.

```sh
claude mcp add --transport http krdf https://mcp.krdf.pl/mcp
```

Aby korzystać z serwera i [skilla KRDF Company Intelligence](skills/krdf-company-intelligence/SKILL.md), uruchom wtyczkę lokalnie lub użyj poniższego polecenia w Claude Code 2.1.275 lub nowszym. Autoryzuj serwer wtyczki przez `/mcp`.

```text
/plugin install krdf-mcp --marketplace f-l-a-s-h-x/krdf-mcp-plugin
```

[Uruchomienie wtyczki lokalnie](docs/installation.md#claude-code-plugin) · [Instalacja z GitHuba i obsługa starszych wersji](docs/installation.md#claude-code-installation-from-github).

### ChatGPT, Claude i inni klienci MCP

Dodaj własne połączenie o nazwie **KRDF** w aplikacji obsługującej zdalne połączenia Streamable HTTP i OAuth. Wprowadź adres `https://mcp.krdf.pl/mcp`, autoryzuj połączenie w przeglądarce i włącz KRDF w rozmowie. Dostępność zależy od aplikacji i ustawień przestrzeni roboczej. [Instrukcje dla poszczególnych aplikacji](docs/installation.md) · [Dane dla AI i przykłady](https://krdf.pl/dane-dla-ai).

## Wypróbuj pytanie biznesowe

- **Identyfikacja firmy.** „Znajdź w KRDF spółkę o numerze KRS 0000401308. Pokaż nazwę rejestrową, KRS, NIP i główny kod PKD”.
- **Weryfikacja dostawcy.** „Dla spółki o numerze KRS 0000401308 podsumuj istotne zmiany w KRS z ostatniego roku, najnowsze dostępne wyniki finansowe i postępowania odnotowane w KRZ. Podaj daty i zaznacz braki w danych”.
- **Poszukiwanie klientów.** „Policz aktywne firmy produkcyjne z województwa mazowieckiego, które w najnowszym zindeksowanym sprawozdaniu wykazały 10–100 mln zł przychodów i dodatni zysk netto. Pokaż do 10 firm według przychodów i podaj rok sprawozdania każdej z nich”.
- **Porównanie z konkurencją.** „Dla mojej firmy o NIP [wpisz NIP] znajdź pięć firm o podobnych przychodach, z tego samego miasta i tej samej klasy PKD. Porównaj ostatnie wyniki i dostępną pomoc publiczną za te same lata sprawozdawcze”.

[Katalog narzędzi](docs/tools.md) · [Pytania testowe](docs/TEST-PROMPTS.md)

## Dostęp i limity

Konto bezpłatne pozwala autoryzować połączenie i wykonać test echo. Premium obejmuje do **200 zapytań MCP o dane dziennie**. Team korzysta ze wspólnej dziennej puli **300 zapytań za opłacone stanowisko przy 2–5 stanowiskach** lub **400 za stanowisko przy 6–10 stanowiskach**. Jedno pytanie w rozmowie może uruchomić kilka zapytań o dane. Limit odnawia się o północy UTC. [Cennik KRDF](https://krdf.pl/premium) · [Regulamin MCP](https://krdf.pl/mcp-terms).

## REST API do integracji

Osobne API KRDF pozwala pobierać profile firm, wyniki wyszukiwania i dane ze sprawozdań finansowych w JSON do systemu CRM, ERP lub własnej aplikacji. API ma własny klucz i zasady rozliczeń. [Dokumentacja i cennik API](https://krdf.pl/api) · [Dokumentacja API po angielsku](https://krdf.pl/en/api) · [Specyfikacja OpenAPI](https://api.krdf.pl/openapi.json).

## Pomoc i prywatność

[Zarządzaj połączeniami MCP i cofaj dostęp](https://krdf.pl/account/integrations) · [Prywatność](PRIVACY.md) · [Kontakt z KRDF](mailto:kontakt@flashx.pl) · [Struktura wtyczki](docs/PLUGIN-STRUCTURE.md) · [Licencja MIT](LICENSE).
