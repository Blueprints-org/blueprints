# Steel Strip Profile

This page demonstrates how to create and visualize steel strip (flat plate) profiles using the Blueprints library. The Blueprints library provides predefined standard profiles as well as the ability to define custom profiles.

We will:

- Create a standard Strip profile and apply a corrosion allowance
- Plot it and inspect its section properties
- Define, plot and inspect a custom Strip profile

## 1. Create a Standard Strip Profile

The standard `Strip` profiles are available from the `standard_profiles` module. Access one of the predefined profiles as a class attribute, for example `STRIP160x5`. This returns a `StripProfile` instance.

```python exec="on" source="material-block" result="ansi" session="strip"
from blueprints.structural_sections.steel.standard_profiles import Strip

strip_profile = Strip.STRIP160x5
print(f"Profile name: {strip_profile.name}")
```

## 2. Apply a Corrosion Allowance (optional)

You can specify a corrosion allowance for the profile using `with_corrosion()`. It returns a new profile, so the standard profile used in the next steps stays unchanged.

```python exec="on" source="material-block" result="ansi" session="strip"
corroded_strip_profile = strip_profile.with_corrosion(corrosion=1.0)
print(f"Profile name: {corroded_strip_profile.name}")
```

## 3. Plot the Standard Profile

Generate a plot of the profile using the `plot()` method to verify its geometry.

```python exec="on" source="material-block" session="strip" result="html" html="true"
fig = strip_profile.plot(show=False)  # use show=True locally to open the plot directly

from io import StringIO  # markdown-exec: hide
import matplotlib.pyplot as plt  # markdown-exec: hide

buffer = StringIO()  # markdown-exec: hide
plt.savefig(buffer, format="svg")  # markdown-exec: hide
print(buffer.getvalue())  # markdown-exec: hide
plt.close("all")  # markdown-exec: hide
```

## 4. Access the Section Properties

Retrieve the section properties (area, perimeter, moments of inertia, section moduli, etc.) using the `section_properties()` method.

```python exec="on" source="material-block" result="ansi" session="strip"
properties = strip_profile.section_properties()
print(f"Area: {properties.area:.1f} mm²")
print(f"Perimeter: {properties.perimeter:.1f} mm")
print(f"Second moment of area about x-axis (ixx_c): {properties.ixx_c:.0f} mm⁴")
print(f"Section modulus (zxx_plus): {properties.zxx_plus:.0f} mm³")
```

## 5. Create a Custom Strip Profile

You can also define a custom strip profile by specifying its width and height.

```python exec="on" source="material-block" session="strip" result="html" html="true"
from blueprints.structural_sections.steel.profile_definitions import StripProfile

custom_strip_profile = StripProfile(
    width=100,  # mm
    height=41,  # mm
)

fig = custom_strip_profile.plot(show=False)  # use show=True locally to open the plot directly

from io import StringIO  # markdown-exec: hide
import matplotlib.pyplot as plt  # markdown-exec: hide

buffer = StringIO()  # markdown-exec: hide
plt.savefig(buffer, format="svg")  # markdown-exec: hide
print(buffer.getvalue())  # markdown-exec: hide
plt.close("all")  # markdown-exec: hide
```

## 6. Access the Custom Profile Properties

Retrieve the section properties of the custom profile in the same way.

```python exec="on" source="material-block" result="ansi" session="strip"
properties = custom_strip_profile.section_properties()
print(f"Area: {properties.area:.1f} mm²")
print(f"Perimeter: {properties.perimeter:.1f} mm")
print(f"Second moment of area about x-axis (ixx_c): {properties.ixx_c:.0f} mm⁴")
print(f"Section modulus (zxx_plus): {properties.zxx_plus:.0f} mm³")
```
