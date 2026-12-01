# Steel RHS Profile

This page demonstrates how to create and visualize RHS (Rectangular Hollow Section) steel profiles using the Blueprints library. The Blueprints library provides predefined standard profiles as well as the ability to define custom profiles.

We will:

- Create a standard RHS profile and apply a corrosion allowance
- Plot it and inspect its section properties
- Define, plot and inspect a custom RHS profile

## 1. Create a Standard RHS Profile

The standard `RHS` profiles are available from the `standard_profiles` module. Access one of the predefined profiles as a class attribute, for example `RHS300x200x16`. This returns an `RHSProfile` instance.

```python exec="on" source="material-block" result="ansi" session="rhs"
from blueprints.structural_sections.steel.standard_profiles import RHS

rhs_profile = RHS.RHS300x200x16
print(f"Profile name: {rhs_profile.name}")
```

## 2. Apply a Corrosion Allowance (optional)

You can specify a corrosion allowance for the inside and the outside of the tube separately using `with_corrosion()`. It returns a new profile, so the standard profile used in the next steps stays unchanged.

```python exec="on" source="material-block" result="ansi" session="rhs"
corroded_rhs_profile = rhs_profile.with_corrosion(corrosion_inside=1, corrosion_outside=2)
print(f"Profile name: {corroded_rhs_profile.name}")
```

## 3. Plot the Standard Profile

Generate a plot of the profile using the `plot()` method to verify its geometry.

```python exec="on" source="material-block" session="rhs" result="html" html="true"
fig = rhs_profile.plot(show=False)  # use show=True locally to open the plot directly

from io import StringIO  # markdown-exec: hide
import matplotlib.pyplot as plt  # markdown-exec: hide

buffer = StringIO()  # markdown-exec: hide
plt.savefig(buffer, format="svg")  # markdown-exec: hide
print(buffer.getvalue())  # markdown-exec: hide
plt.close("all")  # markdown-exec: hide
```

## 4. Access the Section Properties

Retrieve the section properties (area, perimeter, moments of inertia, section moduli, etc.) using the `section_properties()` method.

```python exec="on" source="material-block" result="ansi" session="rhs"
properties = rhs_profile.section_properties()
print(f"Area: {properties.area:.1f} mm²")
print(f"Perimeter: {properties.perimeter:.1f} mm")
print(f"Second moment of area about x-axis (ixx_c): {properties.ixx_c:.0f} mm⁴")
print(f"Section modulus (zxx_plus): {properties.zxx_plus:.0f} mm³")
```

## 5. Create a Custom RHS Profile

You can also define a custom RHS profile by specifying its width, height, wall thicknesses and (optionally) the radius of every corner.

```python exec="on" source="material-block" session="rhs" result="html" html="true"
from blueprints.structural_sections.steel.profile_definitions import RHSProfile

custom_rhs_profile = RHSProfile(
    total_width=300,  # mm
    total_height=350,  # mm
    left_wall_thickness=12,  # mm
    right_wall_thickness=18,  # mm
    top_wall_thickness=9,  # mm
    bottom_wall_thickness=7,  # mm
    top_right_inner_radius=50,  # mm (optional)
    top_left_inner_radius=5,  # mm (optional)
    bottom_right_inner_radius=9,  # mm (optional)
    bottom_left_inner_radius=14,  # mm (optional)
    top_right_outer_radius=55,  # mm (optional)
    top_left_outer_radius=13,  # mm (optional)
    bottom_right_outer_radius=10,  # mm (optional)
    bottom_left_outer_radius=12,  # mm (optional)
)

fig = custom_rhs_profile.plot(show=False)  # use show=True locally to open the plot directly

from io import StringIO  # markdown-exec: hide
import matplotlib.pyplot as plt  # markdown-exec: hide

buffer = StringIO()  # markdown-exec: hide
plt.savefig(buffer, format="svg")  # markdown-exec: hide
print(buffer.getvalue())  # markdown-exec: hide
plt.close("all")  # markdown-exec: hide
```

## 6. Access the Custom Profile Properties

Retrieve the section properties of the custom profile in the same way.

```python exec="on" source="material-block" result="ansi" session="rhs"
properties = custom_rhs_profile.section_properties()
print(f"Area: {properties.area:.1f} mm²")
print(f"Perimeter: {properties.perimeter:.1f} mm")
print(f"Second moment of area about x-axis (ixx_c): {properties.ixx_c:.0f} mm⁴")
print(f"Section modulus (zxx_plus): {properties.zxx_plus:.0f} mm³")
```
