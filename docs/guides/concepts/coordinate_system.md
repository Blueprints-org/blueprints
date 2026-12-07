# Coordinate System of Section Properties and Stresses

Blueprints uses the coordinate system that is common in structural analysis. The underlying [sectionproperties](https://sectionproperties.readthedocs.io) library uses a different one. To prevent mix-ups, Blueprints wraps the results of `sectionproperties` and **always returns them in the Blueprints coordinate system**. This is the default behaviour: there is nothing to enable.

```
    z (vertical, usually strong axis)
        ↑
        |     x (longitudinal beam direction, into screen)
        |    ↗
        |   /
        |  /
        | /
        |/
    ←-----O
    y (horizontal/side, usually weak axis)
```

| Axis | Blueprints                                  | sectionproperties                      |
|------|---------------------------------------------|----------------------------------------|
| x    | longitudinal beam direction (into screen)   | horizontal, positive to the right      |
| y    | horizontal, **positive to the left**        | vertical, positive upwards             |
| z    | vertical, positive upwards                  | longitudinal beam direction            |

The mapping between both systems is:

```
bp_y = -sp_x
bp_z =  sp_y
bp_x =  sp_z
```

## Section properties

`Profile.section_properties()` returns a [`SectionPropertiesYZ`][blueprints.structural_sections.SectionPropertiesYZ] object. The attribute names are the same as in `sectionproperties`, but the values are expressed in the Blueprints coordinate system. For example, `iyy_c` in `sectionproperties` is the second moment of area about the *vertical* axis, whereas `iyy_c` here is the second moment of area about the *horizontal* Blueprints y-axis.

To make sure this is never overlooked, using an attribute that depends on the orientation of the axes (such as `iyy_c`, `zyy_plus`, `cy`, or the principal-axis values `i11_c` and `r11_c`) issues a `CoordinateSystemWarning`. Plain scalars that have nothing to do with the axes are identical in both systems and do not warn: `area`, `perimeter`, `mass`, `ea`, `ga`, `nu_eff`, `e_eff`, `g_eff`, `j`, `gamma`, `delta_s` and the per-node warping functions.

```python
from blueprints.structural_sections.geometric_profiles import RectangularProfile

profile = RectangularProfile(name="Rectangle", width=100.0, height=200.0)
properties = profile.section_properties()

print(properties.area)  # 20000.0 mm²
print(properties.iyy_c)  # about the horizontal y-axis: 100 * 200³ / 12 = 66666666.7 mm⁴ (warns)
print(properties.izz_c)  # about the vertical z-axis: 200 * 100³ / 12 = 16666666.7 mm⁴ (warns)
print(properties.zyy_plus)  # elastic section modulus about y, top fibre (positive z) (warns)
print(properties.syy)  # plastic section modulus about y (warns)
print(properties.asdict())  # all properties, keyed by their attribute names (warns)
```

Properties that were not calculated (for example the warping properties when `warping=False`) are `None`.

If you have checked that the Blueprints coordinate system is what you need, the warning can be silenced with the standard `warnings` module:

```python
import warnings

from blueprints.structural_sections import CoordinateSystemWarning

warnings.simplefilter("ignore", CoordinateSystemWarning)
```

### Naming convention

| Blueprints name                      | sectionproperties name | Remark                                             |
|--------------------------------------|------------------------|----------------------------------------------------|
| `area`, `perimeter`, `j`, …          | same                   | independent of the orientation                     |
| `iyy_c`                              | `ixx_c`                | second moment of area about the horizontal axis    |
| `izz_c`                              | `iyy_c`                | second moment of area about the vertical axis      |
| `iyz_c`                              | `ixy_c` (sign flipped) | product moment of area                             |
| `cy`, `cz`                           | `cx` (sign flipped), `cy` | centroid                                        |
| `zyy_plus` / `zyy_minus`             | `zxx_plus` / `zxx_minus` | section modulus, top / bottom fibre              |
| `zzz_plus` / `zzz_minus`             | `zyy_minus` / `zyy_plus` | section modulus, fibre at positive / negative y  |
| `syy`, `szz`                         | `sxx`, `syy`           | plastic section moduli                             |
| `a_sy`, `a_sz`                       | `a_sx`, `a_sy`         | shear areas                                        |

`plus` and `minus` always refer to the fibre at the positive or negative coordinate **in the Blueprints coordinate system**. Because positive y points to the left, the `plus`/`minus` labels of quantities about the z-axis are swapped with respect to `sectionproperties`.

## Stresses

`Profile.calculate_stress(...)` returns a [`StressPostYZ`][blueprints.structural_sections.StressPostYZ] object. Forces and moments are given in the Blueprints axes (`n`, `v_y`, `v_z` in kN and `m_x`, `m_y`, `m_z` in kNm) and all results are reported in the Blueprints axes as well:

- `get_stress()` returns the stresses per material, expressed in the Blueprints coordinate system and issuing a `CoordinateSystemWarning`. The keys are for example `sig_xx_n`, `sig_xx_my`, `sig_xx_mz`, `sig_xy_vy`, `sig_xz_vz`, `sig_xyz`, `sig_vm` and `material` (x is the longitudinal direction).
- `plot_stress(stress=...)` takes the Blueprints labels, e.g. `"my_xx"`, `"vz_xyz"` or `"vm"`. `plot_stress_vector(stress=...)` takes `"mx_xyz"`, `"vy_xyz"`, `"vz_xyz"`, `"v_xyz"` or `"xyz"`. Any other label (including `sectionproperties` labels such as `"zz"`) raises a `ValueError`.
- `plot_mohrs_circles(y=..., z=...)` takes a position in Blueprints coordinates.

### Sign conventions of forces and moments

The forces and moments follow the Blueprints axes, but the moments are **not** all right-handed about their axis. The signs of the applied moments are:

| Input | Positive value gives                                                      |
|-------|---------------------------------------------------------------------------|
| `m_x` | shear flow that runs **counter-clockwise on screen** (looking along x)    |
| `m_y` | **compression** at positive z (top fibre) and tension at negative z       |
| `m_z` | **tension** at positive y (left side on screen) and compression at negative y |

The signed shear stresses of `get_stress()` follow from these conventions: `sig_xy_mx` and `sig_xz_mx` are the y and z components of the torsional shear flow, so for a positive `m_x` they point counter-clockwise on screen. Their sign changes when `m_x` changes sign. Check these conventions before combining results with moments from another program.

```python
stress_post = profile.calculate_stress(n=100.0, m_y=50.0)
stress = stress_post.get_stress()[0]
print(stress["sig_xx"].max())  # maximum normal stress in N/mm²
stress_post.plot_stress(stress="xx")
```

!!! note "Plots"
    The plots are Blueprints plots: the contour values, titles (e.g. $\sigma_{xx,My}$) and axis labels (`y`, `z`) are all expressed in the Blueprints coordinate system. The cross-section is drawn as you see it when looking along the beam axis, with positive y to the left, so the tick labels of the horizontal axis increase towards the left.

## Reference

::: blueprints.structural_sections.SectionPropertiesYZ
    options:
      show_source: false
      heading_level: 3

::: blueprints.structural_sections.StressPostYZ
    options:
      show_source: false
      heading_level: 3
