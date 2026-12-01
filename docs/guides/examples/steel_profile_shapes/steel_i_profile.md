# Steel I-Profile

This page demonstrates how to create and visualize steel I-profile (I-beam) shapes using the Blueprints library. The I-profile is a common structural steel section, shaped like the capital letter 'I', with two horizontal flanges connected by a vertical web. This geometry efficiently resists bending and shear forces, making it ideal for beams and columns in construction and engineering.

**Key parameters of an I-profile:**

- Top flange width and thickness: the upper horizontal plate
- Bottom flange width and thickness: the lower horizontal plate
- Web thickness: the vertical plate connecting the flanges
- Total height: the overall height from the bottom of the lower flange to the top of the upper flange
- Radii: fillet radii at the junctions between web and flanges for stress reduction

We will:

- Create a standard I-Profile profile and apply a corrosion allowance
- Plot it and inspect its section properties
- Define, plot and inspect a custom I-Profile profile

## 1. Create a Standard I-Profile Profile

Standard I-profiles such as `HEB` are available from the `standard_profiles` module. Access one of the predefined profiles as a class attribute, for example `HEB600`. This returns an `IProfile` instance.

```python exec="on" source="material-block" result="ansi" session="i_profile"
from blueprints.structural_sections.steel.standard_profiles import HEB

heb_profile = HEB.HEB600
print(f"Profile name: {heb_profile.name}")
```

## 2. Apply a Corrosion Allowance (optional)

You can specify a corrosion allowance for the profile using `with_corrosion()`. It returns a new profile, so the standard profile used in the next steps stays unchanged.

```python exec="on" source="material-block" result="ansi" session="i_profile"
corroded_heb_profile = heb_profile.with_corrosion(corrosion=1.5)
print(f"Profile name: {corroded_heb_profile.name}")
```

## 3. Plot the Standard Profile

Generate a plot of the profile using the `plot()` method to verify its geometry.

```python exec="on" source="material-block" session="i_profile" result="html" html="true"
fig = heb_profile.plot(show=False)  # use show=True locally to open the plot directly

from io import StringIO  # markdown-exec: hide
import matplotlib.pyplot as plt  # markdown-exec: hide

buffer = StringIO()  # markdown-exec: hide
plt.savefig(buffer, format="svg")  # markdown-exec: hide
print(buffer.getvalue())  # markdown-exec: hide
plt.close("all")  # markdown-exec: hide
```

## 4. Access the Section Properties

Retrieve the section properties (area, perimeter, moments of inertia, section moduli, etc.) using the `section_properties()` method.

```python exec="on" source="material-block" result="ansi" session="i_profile"
properties = heb_profile.section_properties()
print(f"Area: {properties.area:.1f} mm²")
print(f"Perimeter: {properties.perimeter:.1f} mm")
print(f"Second moment of area about x-axis (ixx_c): {properties.ixx_c:.0f} mm⁴")
print(f"Section modulus (zxx_plus): {properties.zxx_plus:.0f} mm³")
```

## 5. Create a Custom I-Profile Profile

You can also define a custom I-profile by specifying all geometric parameters.

```python exec="on" source="material-block" session="i_profile" result="html" html="true"
from blueprints.structural_sections.steel.profile_definitions import IProfile

custom_i_profile = IProfile(
    top_flange_width=300,  # mm
    top_flange_thickness=20,  # mm
    bottom_flange_width=200,  # mm
    bottom_flange_thickness=10,  # mm
    total_height=600,  # mm
    web_thickness=10,  # mm
    top_radius=15,  # mm (fillet radius at top flange)
    bottom_radius=8,  # mm (fillet radius at bottom flange)
)

fig = custom_i_profile.plot(show=False)  # use show=True locally to open the plot directly

from io import StringIO  # markdown-exec: hide
import matplotlib.pyplot as plt  # markdown-exec: hide

buffer = StringIO()  # markdown-exec: hide
plt.savefig(buffer, format="svg")  # markdown-exec: hide
print(buffer.getvalue())  # markdown-exec: hide
plt.close("all")  # markdown-exec: hide
```

## 6. Access the Custom Profile Properties

Retrieve the section properties of the custom profile in the same way.

```python exec="on" source="material-block" result="ansi" session="i_profile"
properties = custom_i_profile.section_properties()
print(f"Area: {properties.area:.1f} mm²")
print(f"Perimeter: {properties.perimeter:.1f} mm")
print(f"Second moment of area about x-axis (ixx_c): {properties.ixx_c:.0f} mm⁴")
print(f"Section modulus (zxx_plus): {properties.zxx_plus:.0f} mm³")
```
