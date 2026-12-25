# Steel LNP Profile

This page demonstrates how to create and visualize LNP (angle) steel profiles using the Blueprints library. The Blueprints library provides predefined standard profiles as well as the ability to define custom profiles.

We will:

- Create a standard LNP profile and apply a corrosion allowance
- Plot it and inspect its section properties
- Define, plot and inspect a custom LNP profile

## 1. Create a Standard LNP Profile

The standard `LNP` profiles are available from the `standard_profiles` module. Access one of the predefined profiles as a class attribute, for example `LNP100x65x9`. This returns an `LNPProfile` instance.

```python exec="on" source="material-block" result="ansi" session="lnp"
from blueprints.structural_sections.steel.standard_profiles import LNP

lnp_profile = LNP.LNP100x65x9
print(f"Profile name: {lnp_profile.name}")
```

## 2. Apply a Corrosion Allowance (optional)

You can specify a corrosion allowance for the profile using `with_corrosion()`. It returns a new profile, so the standard profile used in the next steps stays unchanged.

```python exec="on" source="material-block" result="ansi" session="lnp"
corroded_lnp_profile = lnp_profile.with_corrosion(corrosion=1.0)
print(f"Profile name: {corroded_lnp_profile.name}")
```

## 3. Plot the Standard Profile

Generate a plot of the profile using the `plot()` method to verify its geometry.

```python exec="on" source="material-block" session="lnp" result="html" html="true"
fig = lnp_profile.plot(show=False)  # use show=True locally to open the plot directly

from io import StringIO  # markdown-exec: hide
import matplotlib.pyplot as plt  # markdown-exec: hide

buffer = StringIO()  # markdown-exec: hide
plt.savefig(buffer, format="svg")  # markdown-exec: hide
print(buffer.getvalue())  # markdown-exec: hide
plt.close("all")  # markdown-exec: hide
```

## 4. Access the Section Properties

Retrieve the section properties (area, perimeter, moments of inertia, section moduli, etc.) using the `section_properties()` method.

```python exec="on" source="material-block" result="ansi" session="lnp"
properties = lnp_profile.section_properties()
print(f"Area: {properties.area:.1f} mm²")
print(f"Perimeter: {properties.perimeter:.1f} mm")
print(f"Second moment of area about x-axis (ixx_c): {properties.ixx_c:.0f} mm⁴")
print(f"Section modulus (zxx_plus): {properties.zxx_plus:.0f} mm³")
```

## 5. Create a Custom LNP Profile

You can also define a custom LNP profile by specifying its width, height, thicknesses and radii.

```python exec="on" source="material-block" session="lnp" result="html" html="true"
from blueprints.structural_sections.steel.profile_definitions import LNPProfile

custom_lnp_profile = LNPProfile(
    total_width=40,  # mm
    total_height=80,  # mm
    web_thickness=4.5,  # mm
    base_thickness=10,  # mm
    root_radius=11,  # mm (optional, can be None)
    back_radius=5,  # mm (optional, can be None)
    web_toe_radius=4,  # mm (optional, can be None)
    base_toe_radius=4,  # mm (optional, can be None)
    name="Custom LNP 40x80x4.5/10",
)

fig = custom_lnp_profile.plot(show=False)  # use show=True locally to open the plot directly

from io import StringIO  # markdown-exec: hide
import matplotlib.pyplot as plt  # markdown-exec: hide

buffer = StringIO()  # markdown-exec: hide
plt.savefig(buffer, format="svg")  # markdown-exec: hide
print(buffer.getvalue())  # markdown-exec: hide
plt.close("all")  # markdown-exec: hide
```

## 6. Access the Custom Profile Properties

Retrieve the section properties of the custom profile in the same way.

```python exec="on" source="material-block" result="ansi" session="lnp"
properties = custom_lnp_profile.section_properties()
print(f"Area: {properties.area:.1f} mm²")
print(f"Perimeter: {properties.perimeter:.1f} mm")
print(f"Second moment of area about x-axis (ixx_c): {properties.ixx_c:.0f} mm⁴")
print(f"Section modulus (zxx_plus): {properties.zxx_plus:.0f} mm³")
```
