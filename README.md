# Quater

**A mobile calculator for everyday lab equations.** Enter the values you know, choose any variable to solve for, and get the answer in the units you work in.

<img src="assets/concentration.png" alt="Quater's Concentration screen: 60 ng of a 200 bp DNA fragment in 1 µL gives 461.54 nM" width="260" align="right">

Wet-lab work keeps coming back to the same few relations: C₁V₁ = C₂V₂, Beer–Lambert, mass ↔ molarity. In practice they are not hard; the friction is rearranging them for whichever variable is missing and converting between ng, µL, nM, bp and kDa without slipping a factor of 1000. Quater removes both steps.

The screenshot shows a typical case: *how concentrated is 60 ng of a 200 bp DNA fragment in 1 µL?* Fill in the three known fields, select **Concentration**, tap **Solve**: 461.54 nM.

### Calculators

| Calculator | Relation | Solves for |
|---|---|---|
| UV/vis | A = ε · c · l | absorbance, concentration, extinction coefficient, path length |
| Concentration | m = M · c · V | mass, molar mass, concentration, volume |
| Weight concentration | ρ = M · c | weight concentration, molar mass, concentration |
| Dilution | C₁V₁ = C₂V₂ | any of the four |
| Diffusion | ⟨x²⟩ = 2Dt, with D = k<sub>B</sub>T / 6πηr | distance, particle radius, time, viscosity, temperature |

Every field has its own unit selector, from kg down to ng, L down to µL, M down to pM, as well as lab-specific units such as Da/kDa and DNA base pairs (bp/kb, at 650 g/mol per bp).

<br clear="right">

## How it works

- **One model, every rearrangement.** Each calculator is a small class listing its variables and one solver per variable. The UI is generated from that list, so the user can solve for whichever variable they pick.
- **SI internally, any unit on screen.** Values are stored in SI units, and units convert at the edges ([`units.py`](units.py)). Mixing units therefore cannot give a wrong answer, and a new unit only needs a name and a conversion factor.
- **Small to extend.** A new calculator is about 15 lines: declare the variables with their units and defaults, then write the solved forms of the equation. See [`models/quater.py`](models/quater.py).

## Tech stack

- **Python** with **[Kivy](https://kivy.org)** for a cross-platform touch UI (layouts in `.kv` files)
- **[Buildozer](https://buildozer.readthedocs.io)** to package the app for Android
- **GitHub Actions** CI that builds a debug APK on push and a signed release AAB (the Google Play format) on each GitHub release ([`.github/workflows`](.github/workflows))

## Run it locally

```bash
git clone https://github.com/Kasper-Arfman/quater.git
cd quater
pip install -r requirements.txt
python main.py
```

On desktop, the window opens at phone proportions.

## Project structure

```
main.py              App entry point and screen navigation
units.py             Unit definitions and SI conversions
models/quater.py     The calculators (variables + solvers)
models/variables.py  Input field with unit selector
models/homescreen.py Calculator menu
models/*.kv          Kivy layouts
tools/               Stand-alone scientific scripts (e.g. centrifugation model)
```

## License

[MIT](LICENSE)
