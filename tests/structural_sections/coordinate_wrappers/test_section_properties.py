"""Tests for SectionPropertiesYZ."""

import warnings
from dataclasses import fields
from typing import NamedTuple

import numpy as np
import pytest
from sectionproperties.analysis import Section
from sectionproperties.post.post import SectionProperties as SpSectionProperties
from sectionproperties.pre.library import angle_section

from blueprints.structural_sections import CoordinateSystemWarning, SectionPropertiesYZ
from blueprints.structural_sections.geometric_profiles.rectangle import RectangularProfile

pytestmark = pytest.mark.filterwarnings("ignore::blueprints.structural_sections.CoordinateSystemWarning")


class PropertyMapping(NamedTuple):
    """How a Blueprints property relates to the raw sectionproperties result.

    bp: name of the Blueprints property.
    sp: name of the raw sectionproperties property it is taken from (bp = sign * sp + offset).
    sign: +1 or -1.
    mirrored: name of the property of the sectionproperties result of the mirrored section that has the same value
        (the mirrored section has sectionproperties axes x, y that are the Blueprints axes y, z), None if it cannot be compared.
    offset: constant added after the sign flip, only used by the principal axis angle phi (the 11-axis points the other way).
    """

    bp: str
    sp: str
    sign: int
    mirrored: str | None
    offset: float = 0.0


# Every property of sectionproperties, written out by hand (not derived from the implementation).
# The plus/minus labels of properties about the z-axis and about the 22-axis swap, because positive y is to the left.
MAPPING = [
    PropertyMapping("area", "area", 1, "area"),
    PropertyMapping("perimeter", "perimeter", 1, "perimeter"),
    PropertyMapping("mass", "mass", 1, "mass"),
    PropertyMapping("ea", "ea", 1, "ea"),
    PropertyMapping("ga", "ga", 1, "ga"),
    PropertyMapping("nu_eff", "nu_eff", 1, "nu_eff"),
    PropertyMapping("e_eff", "e_eff", 1, "e_eff"),
    PropertyMapping("g_eff", "g_eff", 1, "g_eff"),
    PropertyMapping("qy", "qx", 1, "qx"),
    PropertyMapping("qz", "qy", -1, "qy"),
    PropertyMapping("iyy_g", "ixx_g", 1, "ixx_g"),
    PropertyMapping("izz_g", "iyy_g", 1, "iyy_g"),
    PropertyMapping("iyz_g", "ixy_g", -1, "ixy_g"),
    PropertyMapping("cy", "cx", -1, "cx"),
    PropertyMapping("cz", "cy", 1, "cy"),
    PropertyMapping("iyy_c", "ixx_c", 1, "ixx_c"),
    PropertyMapping("izz_c", "iyy_c", 1, "iyy_c"),
    PropertyMapping("iyz_c", "ixy_c", -1, "ixy_c"),
    PropertyMapping("zyy_plus", "zxx_plus", 1, "zxx_plus"),
    PropertyMapping("zyy_minus", "zxx_minus", 1, "zxx_minus"),
    PropertyMapping("zzz_plus", "zyy_minus", 1, "zyy_plus"),
    PropertyMapping("zzz_minus", "zyy_plus", 1, "zyy_minus"),
    PropertyMapping("ry_c", "rx_c", 1, "rx_c"),
    PropertyMapping("rz_c", "ry_c", 1, "ry_c"),
    PropertyMapping("i11_c", "i11_c", 1, "i11_c"),
    PropertyMapping("i22_c", "i22_c", 1, "i22_c"),
    PropertyMapping("phi", "phi", -1, "phi", offset=-180.0),
    PropertyMapping("z11_plus", "z11_minus", 1, "z11_plus"),
    PropertyMapping("z11_minus", "z11_plus", 1, "z11_minus"),
    PropertyMapping("z22_plus", "z22_plus", 1, "z22_plus"),
    PropertyMapping("z22_minus", "z22_minus", 1, "z22_minus"),
    PropertyMapping("r11_c", "r11_c", 1, "r11_c"),
    PropertyMapping("r22_c", "r22_c", 1, "r22_c"),
    PropertyMapping("my_yy", "my_xx", 1, "my_xx"),
    PropertyMapping("my_zz", "my_yy", 1, "my_yy"),
    PropertyMapping("my_11", "my_11", 1, "my_11"),
    PropertyMapping("my_22", "my_22", 1, "my_22"),
    PropertyMapping("j", "j", 1, "j"),
    PropertyMapping("omega", "omega", 1, None),
    PropertyMapping("psi_shear", "psi_shear", 1, None),
    PropertyMapping("phi_shear", "phi_shear", 1, None),
    PropertyMapping("delta_s", "delta_s", 1, "delta_s"),
    PropertyMapping("y_se", "x_se", -1, "x_se"),
    PropertyMapping("z_se", "y_se", 1, "y_se"),
    PropertyMapping("y11_se", "x11_se", 1, "x11_se"),
    PropertyMapping("z22_se", "y22_se", -1, "y22_se"),
    PropertyMapping("y_st", "x_st", -1, "x_st"),
    PropertyMapping("z_st", "y_st", 1, "y_st"),
    PropertyMapping("gamma", "gamma", 1, "gamma"),
    PropertyMapping("a_sy", "a_sx", 1, "a_sx"),
    PropertyMapping("a_sz", "a_sy", 1, "a_sy"),
    PropertyMapping("a_syz", "a_sxy", -1, "a_sxy"),
    PropertyMapping("a_s11", "a_s11", 1, "a_s11"),
    PropertyMapping("a_s22", "a_s22", 1, "a_s22"),
    PropertyMapping("beta_y_plus", "beta_x_plus", 1, "beta_x_plus"),
    PropertyMapping("beta_y_minus", "beta_x_minus", 1, "beta_x_minus"),
    PropertyMapping("beta_z_plus", "beta_y_minus", 1, "beta_y_plus"),
    PropertyMapping("beta_z_minus", "beta_y_plus", 1, "beta_y_minus"),
    PropertyMapping("beta_11_plus", "beta_11_minus", 1, "beta_11_plus"),
    PropertyMapping("beta_11_minus", "beta_11_plus", 1, "beta_11_minus"),
    PropertyMapping("beta_22_plus", "beta_22_plus", 1, "beta_22_plus"),
    PropertyMapping("beta_22_minus", "beta_22_minus", 1, "beta_22_minus"),
    PropertyMapping("y_pc", "x_pc", -1, "x_pc"),
    PropertyMapping("z_pc", "y_pc", 1, "y_pc"),
    PropertyMapping("y11_pc", "x11_pc", 1, "x11_pc"),
    PropertyMapping("z22_pc", "y22_pc", -1, "y22_pc"),
    PropertyMapping("syy", "sxx", 1, "sxx"),
    PropertyMapping("szz", "syy", 1, "syy"),
    PropertyMapping("sf_yy_plus", "sf_xx_plus", 1, "sf_xx_plus"),
    PropertyMapping("sf_yy_minus", "sf_xx_minus", 1, "sf_xx_minus"),
    PropertyMapping("sf_zz_plus", "sf_yy_minus", 1, "sf_yy_plus"),
    PropertyMapping("sf_zz_minus", "sf_yy_plus", 1, "sf_yy_minus"),
    PropertyMapping("s11", "s11", 1, "s11"),
    PropertyMapping("s22", "s22", 1, "s22"),
    PropertyMapping("sf_11_plus", "sf_11_minus", 1, "sf_11_plus"),
    PropertyMapping("sf_11_minus", "sf_11_plus", 1, "sf_11_minus"),
    PropertyMapping("sf_22_plus", "sf_22_plus", 1, "sf_22_plus"),
    PropertyMapping("sf_22_minus", "sf_22_minus", 1, "sf_22_minus"),
]


def _calculate(geometry) -> SpSectionProperties:  # noqa: ANN001
    """Calculate all properties of a sectionproperties geometry."""
    geometry.create_mesh(mesh_sizes=[5.0])
    section = Section(geometry)
    section.calculate_geometric_properties()
    section.calculate_warping_properties()
    section.calculate_plastic_properties()
    return section.section_props


@pytest.fixture(scope="module")
def sp_props() -> SpSectionProperties:
    """Raw sectionproperties result of an asymmetric angle section."""
    return _calculate(angle_section(d=100.0, b=60.0, t=10.0, r_r=0.0, r_t=0.0, n_r=1))


@pytest.fixture(scope="module")
def sp_props_mirrored() -> SpSectionProperties:
    """Raw sectionproperties result of the same angle section, mirrored in the vertical axis (x -> -x)."""
    geometry = angle_section(d=100.0, b=60.0, t=10.0, r_r=0.0, r_t=0.0, n_r=1)
    return _calculate(geometry.mirror_section(axis="y", mirror_point=(0.0, 0.0)))


@pytest.fixture(scope="module")
def from_raw(sp_props: SpSectionProperties) -> SectionPropertiesYZ:
    """The Blueprints version of the raw sectionproperties result."""
    return SectionPropertiesYZ.from_sectionproperties(sp_props)


@pytest.fixture
def rectangle() -> RectangularProfile:
    """Rectangle of 100 (width, horizontal) x 200 (height, vertical) with its centroid at (100, 250)."""
    return RectangularProfile(name="Rectangle", width=100.0, height=200.0, x=100.0, y=250.0)


@pytest.fixture
def bp_props(rectangle: RectangularProfile) -> SectionPropertiesYZ:
    """All section properties of the rectangle in the Blueprints coordinate system."""
    return rectangle.section_properties(geometric=True, plastic=True, warping=True)


class TestSectionPropertiesYZ:
    """Tests for SectionPropertiesYZ."""

    def test_attributes_have_no_prefix(self) -> None:
        """The attributes are named like the properties, without a prefix."""
        names = [field.name for field in fields(SectionPropertiesYZ)]
        assert names
        assert not any(name.startswith("bp_") for name in names)

    def test_asdict_keys_are_the_attribute_names(self, bp_props: SectionPropertiesYZ) -> None:
        """Return the attribute names from asdict."""
        assert set(bp_props.asdict()) == {field.name for field in fields(SectionPropertiesYZ)}

    def test_profile_returns_bp_properties_by_default(self, rectangle: RectangularProfile) -> None:
        """Profile.section_properties returns the Blueprints wrapper without any opt-in."""
        assert isinstance(rectangle.section_properties(), SectionPropertiesYZ)

    def test_not_calculated_properties_are_none(self, rectangle: RectangularProfile) -> None:
        """Properties that were not requested stay None."""
        props = rectangle.section_properties(geometric=True, plastic=False, warping=False)
        assert props.area is not None
        assert props.syy is None
        assert props.gamma is None

    def test_general_properties(self, bp_props: SectionPropertiesYZ) -> None:
        """Orientation independent properties."""
        assert bp_props.area == pytest.approx(20000.0, rel=1e-6)
        assert bp_props.perimeter == pytest.approx(600.0, rel=1e-6)

    def test_centroid(self, bp_props: SectionPropertiesYZ) -> None:
        """Positive y points to the left, so a centroid at x=100 ends up at y=-100."""
        assert bp_props.cy == pytest.approx(-100.0, rel=1e-6)
        assert bp_props.cz == pytest.approx(250.0, rel=1e-6)

    def test_first_moments_of_area(self, bp_props: SectionPropertiesYZ) -> None:
        """First moments are taken about the Blueprints axes."""
        assert bp_props.qy == pytest.approx(20000.0 * 250.0, rel=1e-6)
        assert bp_props.qz == pytest.approx(20000.0 * -100.0, rel=1e-6)

    def test_second_moments_of_area(self, bp_props: SectionPropertiesYZ) -> None:
        """Iyy is about the horizontal axis (height governs), Izz about the vertical axis."""
        assert bp_props.iyy_c == pytest.approx(100.0 * 200.0**3 / 12, rel=1e-6)
        assert bp_props.izz_c == pytest.approx(200.0 * 100.0**3 / 12, rel=1e-6)
        assert bp_props.iyz_c == pytest.approx(0.0, abs=1e-3)

    def test_section_and_plastic_moduli(self, bp_props: SectionPropertiesYZ) -> None:
        """Moduli about y are governed by the height, about z by the width."""
        assert bp_props.zyy_plus == pytest.approx(100.0 * 200.0**2 / 6, rel=1e-6)
        assert bp_props.zyy_minus == pytest.approx(100.0 * 200.0**2 / 6, rel=1e-6)
        assert bp_props.zzz_plus == pytest.approx(200.0 * 100.0**2 / 6, rel=1e-6)
        assert bp_props.zzz_minus == pytest.approx(200.0 * 100.0**2 / 6, rel=1e-6)
        assert bp_props.syy == pytest.approx(100.0 * 200.0**2 / 4, rel=1e-6)
        assert bp_props.szz == pytest.approx(200.0 * 100.0**2 / 4, rel=1e-6)

    def test_warping_properties_present(self, bp_props: SectionPropertiesYZ) -> None:
        """Warping results are available when requested."""
        assert bp_props.j is not None
        assert isinstance(bp_props.omega, np.ndarray)

    def test_all_sectionproperties_fields_are_mapped(self) -> None:
        """Every field of the raw sectionproperties result maps to exactly one Blueprints property, and vice versa."""
        sp_names = [row.sp for row in MAPPING]
        assert len(set(sp_names)) == len(sp_names)
        assert set(sp_names) == {field.name for field in fields(SpSectionProperties)}
        bp_names = [row.bp for row in MAPPING]
        assert len(set(bp_names)) == len(bp_names)
        assert set(bp_names) == {field.name for field in fields(SectionPropertiesYZ)}

    def test_raw_values_are_all_calculated(self, sp_props: SpSectionProperties) -> None:
        """The reference section has a value for every property, so no mapping is tested against None."""
        assert [field.name for field in fields(sp_props) if getattr(sp_props, field.name) is None] == []

    @pytest.mark.parametrize("row", MAPPING, ids=[row.bp for row in MAPPING])
    def test_every_property_is_converted_from_the_raw_value(
        self, row: PropertyMapping, sp_props: SpSectionProperties, from_raw: SectionPropertiesYZ
    ) -> None:
        """Each Blueprints value is the (sign flipped) raw value of the property it is mapped to."""
        raw = getattr(sp_props, row.sp)
        assert np.allclose(getattr(from_raw, row.bp), row.sign * raw + row.offset, rtol=1e-12, atol=0.0)

    def test_sign_flips_are_not_vacuous(self, sp_props: SpSectionProperties) -> None:
        """The reference section is asymmetric, so every property that changes sign is non zero."""
        for row in MAPPING:
            if row.sign == -1:
                assert np.any(np.abs(getattr(sp_props, row.sp)) > 1e-6), row.bp

    @pytest.mark.parametrize("row", [row for row in MAPPING if row.mirrored is not None], ids=lambda row: row.bp)
    def test_property_equals_sectionproperties_of_the_mirrored_section(
        self, row: PropertyMapping, from_raw: SectionPropertiesYZ, sp_props_mirrored: SpSectionProperties, sp_props: SpSectionProperties
    ) -> None:
        """Independent check of the whole mapping.

        Mirroring the section in sectionproperties (x -> -x) gives a section whose sectionproperties x, y
        axes are the Blueprints y, z axes of the original section. So every Blueprints property must equal the
        sectionproperties property of the mirrored section that has the same axis letters (x -> y, y -> z).
        """
        assert row.mirrored is not None
        # sanity check that the mirroring did what is expected: x is flipped, y is not
        assert sp_props_mirrored.cx == pytest.approx(-sp_props.cx)
        assert sp_props_mirrored.cy == pytest.approx(sp_props.cy)

        expected = getattr(sp_props_mirrored, row.mirrored)
        actual = getattr(from_raw, row.bp)
        # the finite element mesh of the mirrored section is not exactly the mirrored mesh
        # phi is compared without modulo: the signed principal values (y11_se, z11_plus, beta_11_plus) depend on the direction of the 11-axis
        abs_tol = 0.5 if row.bp == "phi" else 1e-2
        assert actual == pytest.approx(expected, rel=2e-2, abs=abs_tol)


class TestCoordinateSystemWarning:
    """The orientation dependent attributes warn that the coordinate system has changed."""

    @pytest.mark.parametrize("name", ["iyy_c", "izz_c", "cy", "zyy_plus", "syy", "i11_c", "phi", "a_sy"])
    def test_axis_dependent_attribute_warns(self, bp_props: SectionPropertiesYZ, name: str) -> None:
        """Using an attribute that depends on the axes issues a CoordinateSystemWarning."""
        with pytest.warns(CoordinateSystemWarning, match=f"SectionPropertiesYZ.{name}"):
            getattr(bp_props, name)

    @pytest.mark.parametrize("name", ["area", "perimeter", "mass", "ea", "ga", "nu_eff", "e_eff", "g_eff", "j", "omega", "gamma", "delta_s"])
    def test_axis_independent_attribute_does_not_warn(self, bp_props: SectionPropertiesYZ, name: str) -> None:
        """Attributes that are identical in both coordinate systems do not warn."""
        with warnings.catch_warnings():
            warnings.simplefilter("error", CoordinateSystemWarning)
            getattr(bp_props, name)

    def test_asdict_warns(self, bp_props: SectionPropertiesYZ) -> None:
        """Asdict warns once, not once per attribute."""
        with pytest.warns(CoordinateSystemWarning) as record:
            bp_props.asdict()
        assert len(record) == 1

    def test_repr_does_not_warn(self, bp_props: SectionPropertiesYZ) -> None:
        """Representing the object is not a use of the properties."""
        with warnings.catch_warnings():
            warnings.simplefilter("error", CoordinateSystemWarning)
            assert "iyy_c=" in repr(bp_props)

    def test_unit_stress_warns(self, rectangle: RectangularProfile) -> None:
        """Profile.unit_stress warns, also when the result is cached."""
        for _ in range(2):
            with pytest.warns(CoordinateSystemWarning):
                rectangle.unit_stress()
