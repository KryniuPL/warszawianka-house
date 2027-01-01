# Dragan's House

Strona: https://kryniupl.github.io/warszawianka-house/

Strona ma trzy części, przełączane u góry: `Dom` (parter, piętro, strych, instalacje), `Garaż` (rzut garażu, piwnica, instalacje) i `Działka`. Piętro ma dwa układy: z projektu (domyślny) i wariant z biblioteką. Układ parteru i łazienki na piętrze pochodzi z koncepcji projektantki wnętrz, a okna zewnętrzne i wysokości z rysunków zamiennych projektu. Na piętrze po wskazaniu miejsca widać wysokość pod sufitem i przekrój pokoju, a dla każdego pokoju powierzchnię, wymiary i zestawienie ścian.

Po wybraniu pomieszczenia obok rzutu pojawiają się jego wizualizacje (folder `wizualizacje`). Pliki z przedrostkiem `ai-` to wizualizacje zrobione przez AI (Claude) według rzutów i elewacji, a nie przez projektantkę. Są tak podpisane na stronie i na samych obrazach.

W folderze `spacer` jest spacer 3D po parterze, piętrze i strychu, z oboma układami piętra (`spacer/?uklad=biblioteka` otwiera wariant). Model zrobiło AI (Claude) według rzutów, koncepcji i wizualizacji projektantki, a meble są uproszczone. Spacer wymaga serwera (GitHub Pages wystarczy), nie działa po otwarciu pliku z dysku. Używa biblioteki three.js (licencja MIT), dołączonej do `spacer.js`.

W folderze `spacer-dzialka` jest spacer 3D po działce: ogrodzenie, podjazd, dom z zewnątrz, garaż z pomieszczeniem gospodarczym i ogród. Projekt ogrodu i basen włącza się przyciskami (`spacer-dzialka/?ogrod=1&basen=1`). Z garażu schodzi się do piwnicy (`spacer-dzialka/#silownia`). Są w niej spiżarnia, magazyn, siłownia i strefa mokra z sauną i prysznicem. To też propozycja, nie projekt. Model zrobiło AI (Claude), a wnętrze garażu, drzwi do pomieszczenia gospodarczego i samochód to propozycja, nie projekt. Też wymaga serwera i używa three.js (licencja MIT), dołączonej do `dzialka.js`.

Zakładka `Instalacje` domu ma siedem schematów: wod-kan (`#wodkan`), elektryka (`#elektryka`), ogrzewanie i chłodzenie (`#ogrzewanie`), rekuperacja (`#rekuperacja`), sieć LAN (`#lan`), kamery (`#kamery`) oraz kino w sypialni (`#kino`). Zrobiło je AI (Claude), nie są to projekty branżowe. PDF-y do druku są w folderze `schematy`.

Instalacje garażu są osobno: `#elektryka-garaz`, `#wodkan-garaz`, `#elektryka-piwnica` i `#wodkan-piwnica`. Elektryka garażu ma też rysunek światła, schemat rozdzielnicy i uwagi (`#elektryka-garaz-swiatlo`, `#elektryka-garaz-rozdzielnica`, `#elektryka-garaz-lista`). Wentylacja garażu i piwnicy: `#wentylacja-garaz`, `#wentylacja-piwnica`, `#wentylacja-przekroj`, `#wentylacja-lista`. To też propozycja, do sprawdzenia przez elektryka, hydraulika i projektanta wentylacji. Wnętrze garażu jest odtworzone z planu działki, a nie z rzutu projektu G57c. Podcień z przodu (murowany szczyt na dwóch kolumnach, 1,2 m przed bramą) to zmiana względem G57c, do policzenia przez konstruktora. Doprowadzenie internetu, wody, prądu i kanalizacji jest na planie działki, w warstwie „Przyłącza”.

Wartości są orientacyjne. Przed zamówieniem mebli trzeba zmierzyć pomieszczenia na miejscu.

## Uruchomienie

Otwórz `index.html` w przeglądarce. Strona nie wymaga budowania. Z sieci pobiera tylko krój pisma z Google Fonts.

## GitHub Pages

Strona publikuje się z gałęzi `main`, katalog główny (`/`), po każdym wypchnięciu zmian.
