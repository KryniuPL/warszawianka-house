# Dragan's House

Strona: https://kryniupl.github.io/warszawianka-house/

Strona pokazuje rzut parteru, piętra i strychu oraz plan działki, przełączane u góry. Piętro ma dwa układy: z projektu (domyślny) i wariant z biblioteką. Układ parteru i łazienki na piętrze pochodzi z koncepcji projektantki wnętrz, a okna zewnętrzne i wysokości z rysunków zamiennych projektu. Na piętrze po wskazaniu miejsca widać wysokość pod sufitem i przekrój pokoju, a dla każdego pokoju powierzchnię, wymiary i zestawienie ścian.

Po wybraniu pomieszczenia obok rzutu pojawiają się jego wizualizacje (folder `wizualizacje`). Pliki z przedrostkiem `ai-` to wizualizacje zrobione przez AI (Claude) według rzutów i elewacji, a nie przez projektantkę. Są tak podpisane na stronie i na samych obrazach.

W folderze `spacer` jest spacer 3D po parterze, piętrze i strychu, z oboma układami piętra (`spacer/?uklad=biblioteka` otwiera wariant). Model zrobiło AI (Claude) według rzutów, koncepcji i wizualizacji projektantki, a meble są uproszczone. Spacer wymaga serwera (GitHub Pages wystarczy), nie działa po otwarciu pliku z dysku. Używa biblioteki three.js (licencja MIT), dołączonej do `spacer.js`.

Zakładka `Instalacje` ma siedem schematów: wod-kan (`#wodkan`), elektryka (`#elektryka`), ogrzewanie i chłodzenie (`#ogrzewanie`), rekuperacja (`#rekuperacja`), sieć LAN (`#lan`), kamery (`#kamery`) oraz kino w sypialni (`#kino`). Zrobiło je AI (Claude), nie są to projekty branżowe. PDF-y do druku są w folderze `schematy`. Doprowadzenie internetu, wody, prądu i kanalizacji jest na planie działki, w warstwie „Przyłącza”.

Wartości są orientacyjne. Przed zamówieniem mebli trzeba zmierzyć pomieszczenia na miejscu.

## Uruchomienie

Otwórz `index.html` w przeglądarce. Strona nie wymaga budowania. Z sieci pobiera tylko krój pisma z Google Fonts.

## GitHub Pages

Strona publikuje się z gałęzi `main`, katalog główny (`/`), po każdym wypchnięciu zmian.
