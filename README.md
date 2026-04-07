# Audio Visuel Menu System - Quick Reference

## Architecture (Optimized for Small Screens)

### Key Changes from Standard:
1. **All text is SHORT** (≤20 chars per line) to fit 8-char wide calculator screens
2. **Central navigation control** in main loop (not inside menu functions)
3. **Status bar** shows available keys: `B:0|P:8|N:9|Pa:1/2`
4. **Text display** uses `affiche()` helper with pause (`[Entree]`)

## Navigation Keys
- **0** = Back to previous menu
- **8** = Previous page
- **9** = Next page
- **1-3** = Select option
- Press Enter after reading to continue

## File Structure

### MenuBuilder.py
- `Menu` class: Display and pagination
- `MenuManager` class: Navigation history
- `create_menu_from_dict()`: Build menu from nested dict

### fourier_math.py
Functions use `affiche(titre, lignes)` pattern:
```python
def example():
    affiche("TITLE", [
        "Line 1 (short)",
        "Line 2 (short)",
        "Line 3"
    ])
```

### main.py
- Creates menu structure
- Main loop handles all input processing
- Status bar formatting
- Navigation dispatch

## Best Practices for Small Screens

1. **Keep lines under 20 chars**
   - Use abbreviations: integr, freq, etc.
   - Break formulas across multiple lines

2. **Use pause points**
   - Always end info screens with `[Entree]`
   - Allows time to read on small display

3. **Compress information**
   - Formulas only, no explanations
   - Use symbols: =, <->, |, /, etc.
   - Numbers over text

4. **Menu structure**
   - Max 3 items per page (visible at once)
   - Use nested menus instead of long lists
   - Status bar tells user what's possible

## Current Menu Structure

```
Accueil
├── Serie Fourier
│   ├── Definition
│   ├── Proprietes
│   ├── Ex 1
│   └── Ex 2
├── TF & TFI
│   ├── Definition
│   ├── Dirac
│   └── Proprietes (submenu with 5 items)
├── Filtrage
│   ├── Types filtres
│   ├── Temps<->Freq
│   ├── Analyse signal
│   └── Spectre
└── Outils
    ├── Conversions (Hz/Period)
    └── Calculs (BW, Nyquist)
```

## MicroPython Compatible
✓ No enumerate(), set(), any()
✓ No .format() - manual string concat
✓ No f-strings
✓ Manual while loops
✓ Simple classes only
