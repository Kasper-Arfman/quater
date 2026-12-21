# Quater

<p align="center">
  <img src="docs/images/home.png" alt="The menu with all calculators" width="32%">
  <img src="docs/images/concentration.png" alt="Quater's Concentration screen: 60 ng of a 200 bp DNA fragment in 1 µL gives 461.54 nM" width="32%">
  <img src="docs/images/units.png" alt="Choosing a prefix and unit for the mass" width="32%">
</p>



**A mobile calculator for everyday lab equations.** Enter the values you know, choose any variable to solve for, and get the answer in the units you want.

Lab work keeps coming back to the same few relations: C₁V₁ = C₂V₂, Beer–Lambert, mass ↔ molarity. In practice they are not hard; the friction is rearranging them for whichever variable is missing and converting between ng, µL, nM, bp and kDa without slipping a factor of 1000. Quater makes this a breeze.

Let's take some examples of common lab calculations.
* **Conversions between unit types** (*e.g.* g/L ↔ mol/L). How concentrated is 60 ng of a 200 bp DNA fragment in 1 µL? Fill in the three known fields, select *Concentration*, tap *Solve* and get the answer, 461.54 nM, in the desired unit (see the middle screenshot).
* **Preparing stocks**. How much powder do I weigh to make a 250 mM solution in 50 mL? It's the same formula, solved for a different quantity (mass). No need to rearrange formulas, Quater does this for you. Simply select *Mass* and you are all set!
* **Unit conversions**. What's 60 Fahrenheit in Kelvin? Easy! Find the entry field for *Temperature*, select unit *Fahrenheit*, enter the value 60, and select unit *Kelvin*. The same box now displays the answer (288.71 K)!
* **Forget about constants**. Question: What's 6π times the viscosity of water at room temperature? Answer: a nuisance! There is no need to remember constants and type them into your calculator, Quater does this for you! That's why Quater is faster than other calculators, even if you have the formula memorized.

## Calculators
* **UV/vis** (Beer-Lambert). A = ε · c · l
* **Concentration**. m = M · c · V
* **Weight concentration**. If using weight concentration ρ (units g/L). ρ = M · c
* **Dilution**. C₁V₁ = C₂V₂
* **Diffusion**. ⟨x²⟩ = 2Dt, with D = k<sub>B</sub>T / 6πηr
* **Gas law**. p · V = n · R · T

Every field lets you combine a prefix (milli, micro, nano, ...) with a unit. Besides SI and lab units such as nM, Å, kDa and mg/dL, there are inches, ounces, gallons, psi and °F. For biomolecules, enter a molar mass by length: base pairs (650 g/mol), DNA or RNA nucleotides (330 and 340 g/mol) or amino acids (110 g/mol).

Is there a formula you would like me to add? Shoot me a message and I will happily add it!


## How to use it
**On mobile (Android 7 or newer)**

Download the `.apk` file from the [latest release](https://github.com/Kasper-Arfman/quater/releases/latest) on your phone and open it to install.

**On PC** (Python 3.11 – 3.13)
```bash
git clone https://github.com/Kasper-Arfman/quater.git
cd quater
pip install -r requirements.txt
python main.py
```

## How it works - the code

- **One model, every rearrangement.** Each calculator is a declaration of its variables, each with the formula that solves for it. The UI is generated from that, so the user can solve for whichever variable they pick.
- **SI internally, any unit on screen.** Values are stored in SI units, but can be displayed in various formats ([`units.py`](quater/units.py)). Because computations are always done in SI, you will never get a wrong answer by mixing units.
- **Logic separate from UI.** The equations, units and number handling are plain Python without any Kivy imports, so they are easy to test.
- **Checked definitions.** The tests solve every calculator for each of its variables and verify that all rearrangements agree with each other.

Adding a calculator only takes a definition in [`calculators.py`](quater/calculators.py). Every unit of the same kind, with its prefixes, becomes available automatically:

```python
WEIGHT_CONCENTRATION = Calculator(
    name="Weight concentration",
    formula="ρ = M · c",
    target="c",
    variables=(
        Variable("rho", "ρ", "Weight concentration",
                 default=1, unit=u.GRAM_PER_LITER, solve=lambda M, c: M * c),
        Variable("M", "M", "Molar mass",
                 default=1, unit=u.GRAM_PER_MOLE, solve=lambda rho, c: rho / c),
        Variable("c", "c", "Concentration",
                 default=1, unit=u.MOLAR, solve=lambda rho, M: rho / M),
    ),
)
```

## Tech stack

- **Python** with **[Kivy](https://kivy.org)** for a cross-platform touch UI (layouts in `.kv` files)
- **[Buildozer](https://buildozer.readthedocs.io)** to package the app for Android, targeting Android 16 (API 36)
- **pytest** and **Ruff** for testing and linting
- **GitHub Actions** to run the tests, build a debug APK on each push, and attach a signed APK and AAB (the Google Play format) to each GitHub release

## Project structure

```
main.py                  Entry point
quater/units.py          Unit definitions and SI conversions
quater/calculator.py     The model: an equation, solvable for any variable
quater/calculators.py    The calculators in the app
quater/numbers.py        Reading and formatting numbers
quater/ui/               Kivy screens, widgets and theme
tests/                   Unit and UI tests
android/                 Android packaging, and how to make a release
tools/                   Build helpers and stand-alone scientific scripts
```

## Development

```bash
pip install -r requirements-dev.txt
pytest
ruff check .
```

## License

[MIT](LICENSE)
