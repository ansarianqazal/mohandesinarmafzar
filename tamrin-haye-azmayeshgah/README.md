# Tamrin-haye Azmayeshgah-e Mohandesi-ye Narmafzar

Shesh tamrin-e terminali ba Python 3. Tamrin-ha ba filename Finglish namgozari shode-and.

## Tamrin-ha

| Tamrin | File | Tozih |
|---|---|---|
| 1 | [1-araaye-miyangin.py](1-araaye-miyangin.py) | Sakhte 100 adad tasadofi va miyangin-e window-haye se-tayi-ye motavali (98 natije) |
| 2 | [2-namayesh-paket-haye-shabake.py](2-namayesh-paket-haye-shabake.py) | Entekhab interface va namayesh 100 packet ba Scapy |
| 3 | [3-bazi-mar.py](3-bazi-mar.py) | Snake dar terminal, harekat WASD/arrow, khordan item, score va Game Over |
| 4 | [4-barresi-va-sakht-e-ramz.py](4-barresi-va-sakht-e-ramz.py) | Check shart-haye password va sakht-e password-e ghavi |
| 5 | [5-bazi-hads-e-adad.py](5-bazi-hads-e-adad.py) | Bazi adad ba 3 level, chance-ha va restart |
| 6 | [6-modiriat-parking.py](6-modiriat-parking.py) | Sabt mashin, datetime vorood/khorooj va hesab-e hazine |

## Ejra

Python 3.10+ pishnahad mishavad. Az terminal dar folder-e tamrin-ha:

```bash
python 1-araaye-miyangin.py
python 2-namayesh-paket-haye-shabake.py
python 3-bazi-mar.py
python 4-barresi-va-sakht-e-ramz.py
python 5-bazi-hads-e-adad.py
python 6-modiriat-parking.py
```

Baraye Tamrin 2, Scapy ra nasb konid:

```bash
python -m pip install scapy
```

Capture-e packet momken ast be dastresi Administrator (Windows) ya root (Linux) niaz dashte bashad. Tamrin 2 faghat packet-haye interface entekhab-shode ra capture mikonad; packet-ha dar network haye shakhsi va ba ejaze capture konid.

## Tozihat va farz-haye mohasebe

- Tamrin 1 baraye har 3 adad-e motavali, yek miyangin hesab mikonad. Pas 100 adad, 98 miyangin midahad (window-ha overlap darand).
- Tamrin 2 interface-ha ra az system migirad va pas az entekhab, 100 packet-e baadi ra capture mikonad.
- Tamrin 3 dar Windows az `msvcrt` va dar Linux/macOS az terminal raw input estefade mikonad.
- Tamrin 4 az `secrets` baraye sakht-e password-e random estefade mikonad.
- Tamrin 5 input-e gheyre-adadi ya hads-e kharej az range ro ba error handle mikonad va chance ra kam nemikonad.
- Tamrin 6 format datetime `YYYY-MM-DD HH:MM` ast. Har saat-e shoroo-shode yek saat hesab mishavad; hazine 20 toman vorood + 10 toman baraye har saat ast. Agar moddat bishtar az 8 saat bashad, 20% takhfif az kol hazine (vorood ham) kam mishavad. Saat-e khorooj nabayad ghabl az vorood bashad.
