# Steel CHS Profile

This page demonstrates how to create and visualize CHS (Circular Hollow Section) steel profiles using the Blueprints library. The Blueprints library provides predefined standard profiles as well as the ability to define custom profiles.

We will:

- Create a standard CHS profile and apply a corrosion allowance
- Plot it and inspect its section properties
- Define, plot and inspect a custom CHS profile

## 1. Create a Standard CHS Profile

The standard `CHS` profiles are available from the `standard_profiles` module. Access one of the predefined profiles as a class attribute, for example `CHS139_7x10`. This returns a `CHSProfile` instance.

```python exec="on" source="material-block" result="ansi" session="chs"
from blueprints.structural_sections.steel.standard_profiles import CHS

chs_profile = CHS.CHS139_7x10
print(f"Profile name: {chs_profile.name}")
```

## 2. Apply a Corrosion Allowance (optional)

You can specify a corrosion allowance for the inside and the outside of the tube separately using `with_corrosion()`. It returns a new profile, so the standard profile used in the next steps stays unchanged.

```python exec="on" source="material-block" result="ansi" session="chs"
corroded_chs_profile = chs_profile.with_corrosion(corrosion_inside=1, corrosion_outside=2)
print(f"Profile name: {corroded_chs_profile.name}")
```

## 3. Plot the Standard Profile

Generate a plot of the profile using the `plot()` method to verify its geometry.

```python exec="on" source="material-block" session="chs" result="html" html="true"
fig = chs_profile.plot(show=False)  # use show=True locally to open the plot directly

from io import StringIO  # markdown-exec: hide
import matplotlib.pyplot as plt  # markdown-exec: hide

buffer = StringIO()  # markdown-exec: hide
plt.savefig(buffer, format="svg")  # markdown-exec: hide
print(buffer.getvalue())  # markdown-exec: hide
plt.close("all")  # markdown-exec: hide
```

## 4. Access the Section Properties

Retrieve the section properties (area, perimeter, moments of inertia, section moduli, etc.) using the `section_properties()` method.

```python exec="on" source="material-block" result="ansi" session="chs"
properties = chs_profile.section_properties()
print(f"Area: {properties.area:.1f} mm²")
print(f"Perimeter: {properties.perimeter:.1f} mm")
print(f"Second moment of area about x-axis (ixx_c): {properties.ixx_c:.0f} mm⁴")
print(f"Section modulus (zxx_plus): {properties.zxx_plus:.0f} mm³")
```

## 5. Create a Custom CHS Profile

You can also define a custom CHS profile by specifying its outer diameter and wall thickness.

```python exec="on" source="material-block" session="chs" result="html" html="true"
from blueprints.structural_sections.steel.profile_definitions import CHSProfile

custom_chs_profile = CHSProfile(
    outer_diameter=150,  # mm
    wall_thickness=10,  # mm
)

fig = custom_chs_profile.plot(show=False)  # use show=True locally to open the plot directly

from io import StringIO  # markdown-exec: hide
import matplotlib.pyplot as plt  # markdown-exec: hide

buffer = StringIO()  # markdown-exec: hide
plt.savefig(buffer, format="svg")  # markdown-exec: hide
print(buffer.getvalue())  # markdown-exec: hide
plt.close("all")  # markdown-exec: hide
```

## 6. Access the Custom Profile Properties

Retrieve the section properties of the custom profile in the same way.

```python exec="on" source="material-block" result="ansi" session="chs"
properties = custom_chs_profile.section_properties()
print(f"Area: {properties.area:.1f} mm²")
print(f"Perimeter: {properties.perimeter:.1f} mm")
print(f"Second moment of area about x-axis (ixx_c): {properties.ixx_c:.0f} mm⁴")
print(f"Section modulus (zxx_plus): {properties.zxx_plus:.0f} mm³")
```
