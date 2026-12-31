# wtfpl.cz

Zdrojové soubory webu [wtfpl.cz](https://wtfpl.cz/). Stávající hosting zůstává zachovaný.

## Nasazení

Workflow **Deploy WTFPL.cz via FTP** je zatím ruční:

1. V Settings → Secrets and variables → Actions nastavte `FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD`.
2. V Actions spusťte workflow na větvi `main` s volbou `publish` vypnutou. Jen porovná soubory na serveru a v repozitáři.
3. Před nasazením lze jednorázově ověřit zápis volbou `test_write` (s `publish` vypnutou). Test vytvoří náhodně pojmenované dočasné soubory, ověří přenos i přejmenování přes existující testovací soubor a odstraní je. Nemění soubory webu.
4. Po kontrole spusťte workflow ještě jednou s volbou `publish` zapnutou (`test_write` vypnutou). Nahraje a ověří pouze soubory, které se liší.

Cílový adresář je `/www/wtfpl.cz`, port 21. Nasazuje se jen `index.html` a obsah `img/`, žádné jiné soubory repozitáře. Existující soubory mimo tento rozsah se nemažou ani neupravují. Adresáře pro nové vnořené soubory musí na serveru existovat. Při výpadku přenosu se veřejný soubor nepřepisuje neúplným souborem; je potřeba, aby FTP server podporoval přejmenování do cílového názvu.

**Pozor:** hosting nabízí pouze nešifrované FTP. Heslo je uložené v GitHub Secrets, ale při připojení se přenáší bez šifrování. Pokud to hosting umožní, použijte vyhrazený FTP účet omezený na `/www/wtfpl.cz` a unikátní heslo.
