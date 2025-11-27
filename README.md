# Paint (Rajzolo) Program - ZSI Projekt

**Hallgato:** ZSOMBOK IMRE (Monogram: ZSI)

## Feladat leirasa
A program egy fejlett grafikus rajzolo alkalmazas, amely lehetove teszi szabadkezi rajzok es geometriai alakzatok elhelyezeset a vasznon. A felhasznalo valtoztathatja a ceruza szinet, meretet, valamint a hatter szinet is. A program tartalmaz radir funkciot es kepmentesi lehetoseget is.

## Modulok es fuggvenyek

### 1. Beepitett modulok
- `tkinter`: A grafikus felulet es az esemenykezeles (eger kattintas, huzas).
- `tkinter.colorchooser`: Szinvalaszto ablak.
- `tkinter.filedialog`: Mentesi ablak.

### 2. Kulso modul (Bemutatando)
- `Pillow (PIL)`:
  - `Image.new()`: Kepmemoria kezelese.
  - `ImageDraw.Draw()`: Rajzolo objektum.
  - `save()`: Kep exportalasa PNG formatumban.

### 3. Sajat modulok
**fajl_kezelo_ZSI.py**
- Osztaly: `FajlKezelo_ZSI`
- Fuggveny: `mentes_ZSI()`: Kimentés lemezre.
- Fuggveny: `uj_vaszon_ZSI()`: Új munkalap létrehozása.

**rajz_motor_ZSI.py**
- Osztaly: `RajzMotor_ZSI`
- Fuggveny: `mod_valtas_ZSI()`: Váltás ceruza, radír és alakzatok között.
- Fuggveny: `mozgatas_ZSI()`: A rajzolás logikája egérmozgáskor.
- Fuggveny: `befejezes_ZSI()`: Alakzatok (vonal, téglalap, kör) végleges kirajzolása az egér felengedésekor.

## Inditas
A program a `main.py` futtatasaval indul.
Szukseges csomag: `pillow`
