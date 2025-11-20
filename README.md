Szkript nyelvek (DUEN-ISR-116) beadandó - Sorozat Katalógus 

Hallgató: Prantner Ákos (EI687B)


Feladat leírása

A projekt célja egy Tkinter alapú grafikus alkalmazás fejlesztése, amelyben a felhasználó saját sorozatokat, értékeléseket és Top 10 kedvenc listákat kezelhet.  
A program objektumorientált felépítésű és több modulra van bontva.

A program funkciói:
- Sorozatok rögzítése, szerkesztése, törlése.
- Keresés és rendezés (Cím, Év, IMDb értékelés, Évadok száma szerint).
- Egyéni értékelések mentése (pontszám + megjegyzés).
- Saját Top 10 kedvenc sorozat és Top 10 kedvenc karakter megadása.

Modulok és függvények

1. main.py
- A program belépési pontja.  
- Létrehozza a fő Tkinter ablakot (`root`) és elindítja az alkalmazást (`PAApp`).

2. pa_models.py
- Osztály: `PASeries`**
  - Saját osztály a monogrammal (PA).
  - Adattagok: `title`, `year`, `genre`, `imdb_rating`, `imdb_id`, `seasons`.
  - Függvények:
    - `pa_key()` – visszaadja a sorozat nevét formázva (pl. *The Witcher (2019)*).

3. pa_storage.py
- A fájlkezelésért felelős modul.
- Tartalmazza az adatbetöltő és mentés függvényeket:
  - `pa_load_series()`, `pa_save_series()` – sorozatok kezelése.
  - `pa_load_ratings()`, `pa_save_ratings()` – egyéni értékelések.
  - `pa_top10_load()`, `pa_top10_save()` – Top 10 sorozat.
  - `pa_top10c_load()`, `pa_top10c_save()` – Top 10 karakter.
- Minden függvény biztosítja, hogy a `data` mappa és a fájlok automatikusan létrejöjjenek, ha nem léteznek.

4. pa_app.py
- A fő grafikus felület (GUI).
- Osztály: PAApp
  - Kezeli az eseményeket és a felhasználói interakciókat.
  - Fülek:  
    1. Katalógus, sorozatok listázása, szerkesztése, keresése és rendezése.  
    2. Egyéni értékelés saját pontszám és megjegyzés mentése.  
    3. Top 10 kedvenc sorozat megadása.  
    4. Top 10 kedvenc karakter kedvenc megadása.

  - Fontos függvények:
    - `build_ui()` – a teljes grafikus felület felépítése.
    - `build_sort_controls()` – rendezési gombsor létrehozása.
    - `on_search()` – keresés a katalógusban.
    - `sort_by()` – rendezés cím, év, IMDb vagy évad szerint.
    - `on_save()` / `on_delete()` / `on_new()` – CRUD műveletek.
    - `on_rate_save()` – egyéni értékelés mentése.
    - `on_top10_save()` / `on_top10c_save()` – kedvenc listák mentése.
    
