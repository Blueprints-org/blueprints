# Nominal Concrete Cover

Calculating the nominal concrete cover is an important step in the design of reinforced concrete structures.
The concrete cover is the thickness of concrete that separates the reinforcing steel from the environment.
It protects the steel from corrosion and ensures the durability of the structure.
The nominal concrete cover is the value specified on the drawings: the minimum cover plus an allowance for deviation in execution (EN 1992-1-1:2004 art. 4.4.1.1).

`Blueprints` provides a simple way to calculate the nominal concrete cover using EN 1992-1-1:2004.
This example can be followed step by step by first importing the necessary classes and functions.

```python exec="on" source="material-block" result="ansi" session="nominal_concrete_cover"
from blueprints.checks.eurocode.concrete.nominal_concrete_cover import NominalConcreteCover
from blueprints.codes.eurocode.en_1992_1_1_2004.chapter_4_durability_and_cover.constants import (
    AbrasionClass,
    CastingSurface,
    NominalConcreteCoverConstants,
)
from blueprints.codes.eurocode.en_1992_1_1_2004.chapter_4_durability_and_cover.table_4_3 import Table4Dot3ConcreteStructuralClass
from blueprints.materials.concrete import ConcreteMaterial, ConcreteStrengthClass
```

Define the concrete material properties to be used in the calculation:

```python exec="on" source="material-block" result="ansi" session="nominal_concrete_cover"
concrete_material = ConcreteMaterial(concrete_class=ConcreteStrengthClass.C30_37)
```

Calculate the structural class by its exposure classes, design working life and other parameters:

```python exec="on" source="material-block" result="ansi" session="nominal_concrete_cover"
structural_class = Table4Dot3ConcreteStructuralClass(
    exposure_classes=["XC1"],
    design_working_life=100,
    concrete_material=concrete_material,
    plate_geometry=False,
    quality_control=False,
)
```

Start the nominal concrete cover calculation:

```python exec="on" source="material-block" result="ansi" session="nominal_concrete_cover"
calculation = NominalConcreteCover(
    reinforcement_diameter=32,
    nominal_max_aggregate_size=32,
    constants=NominalConcreteCoverConstants(),
    structural_class=structural_class,  # or by its number, for example 4 in the case of S4
    carbonation="XC1",
    delta_c_dur_gamma=10,
    delta_c_dur_add=0,
    casting_surface=CastingSurface.PREPARED_GROUND,
    uneven_surface=False,
    abrasion_class=AbrasionClass.NA,
)
```

Then just print the results:

```python exec="on" source="material-block" result="ansi" session="nominal_concrete_cover"
print(
    f"Structural class: {structural_class}\n\n"
    f"C,min,dur: {calculation.c_min_dur()} mm\n"
    f"C,min,b: {calculation.c_min_b()} mm\n"
    f"C,min,total: {calculation.c_min_total()} mm\n"
    f"\tCover increase due to uneven surface: {calculation.cover_increase_for_uneven_surface()} mm\n"
    f"\tCover increase due to abrasion: {calculation.cover_increase_for_abrasion_class()} mm\n\n"
    f"Nominal concrete cover: {calculation.value()} mm\n"
    f"\tC,nom: {calculation.c_nom()} mm\n"
    f"\tMinimum cover with regard to casting surface: {calculation.minimum_cover_with_regard_to_casting_surface()} mm\n\n"
)
```

You could also use the `NominalConcreteCover` to get a latex representation of the calculation by using:

```python exec="on" source="material-block" result="ansi" session="nominal_concrete_cover"
print(calculation.latex())
```

You could use an external service like [lagrida](https://latexeditor.lagrida.com/) to render the latex code or use this output inside a latex or word document of your choice.
