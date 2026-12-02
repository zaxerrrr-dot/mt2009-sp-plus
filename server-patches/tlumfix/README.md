# tlumfix – nazwy NPC i szyldy straganów w języku gracza

Znacznik `MT2009_PLUS_TL_FIX_20261120_V1` (20.11.2026, właściciel: „Ogarnij te wszystkie błędy tłumaczenia” – zgłoszenia
z kanału „Translation issues (german)”, `cache/yohara/tlumaczenia-zgloszenia-2026-11-20/`). Nakładana **po** `language`
(potrzebuje `mt2009_language.{h,cpp}` nakładki) – na końcu listy łatek.

| Plik | Co |
|---|---|
| `char.cpp` | `CHARACTER::EncodeInsertPacket` (`npc name`): klient bierze nazwę NPC z pakietu serwera (potwora – z własnego `mob_names`), więc gracz w innym języku widział polskie nazwy NPC (Kowal, Handlarka Różności, Starsza Pani …). Teraz NPC, którego nazwa to nazwa z `mob_proto`, dostaje nazwę z `lang/<kod>/mob_names.tsv` czytelnika (brak – angielska, brak – polska). Własne nazwy (pet, wierzchowiec, sprzedawca) zostają. |
| `ikarus_shop_manager.cpp` | `EncodeInsertShopEntity` (`shop sign`) i `SendShopOpenClientPacket` (`shop window`): szyld straganu i tytuł okna sklepu w języku czytelnika – `Mt2009ShopSignFor` (nakładka `mt2009_language.cpp`): szyld z list botów to tekst słownika (`lang/<kod>/50_shop_signs.tsv`), szyld sklejony przez bota („<przedmiot> +9 … TANIO”) dostaje nazwę przedmiotu z protów i ostatnie słowo w języku czytelnika. Szyld gracza zostaje, chyba że słownik zna go słowo w słowo. |

Linux: `python3 apply_tlumfix.py <game/src>`; Windows: `Apply-TlumfixPatch.ps1` (`tools/port/Apply-MT2009PlusEngine.ps1`, na końcu).
Edycja już nałożona jest pomijana; edycja, której stary kod nie występuje dokładnie raz, zatrzymuje całość, zanim cokolwiek
zostanie zapisane.

Reszta poprawek tej rundy (bez zmian silnika): nakładka `mt2009_language.cpp` – „Nazwa (szczegół)” i sama nazwa
przedmiotu / potwora tłumaczone, gdy cały tekst nie ma tłumaczenia (opcje Kamienia Duchowego Buffi „Błogosławieństwo Buffi
(G1)”, kamienie smoka „Onyks (Zwykły, Najniższy)”); słowniki `linux-port/docker/game/lang/{en,de}` (questy, komunikaty
C++, obszary Bossa Świata, eventy, wojny gildii); `item_names.tsv` / `mob_names.tsv` wszystkich języków uzupełnione
nazwami klienta (`tools/i18n/fill_server_names.py`).
