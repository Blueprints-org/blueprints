"""Tests for shear strength checks according to Eurocode 3."""

import numpy as np
import pytest

from blueprints.checks.eurocode.steel.strength_shear import CheckStrengthShearClass12, CheckStrengthShearClass34
from blueprints.codes.eurocode.en_1993_1_1_2005.chapter_3_materials.table_3_1 import SteelStrengthClass
from blueprints.materials.steel import SteelMaterial
from blueprints.structural_sections.steel.profile_definitions.i_profile import IProfile
from blueprints.structural_sections.steel.steel_cross_section import SteelCrossSection


class TestCheckStrengthShearClass12:
    """Tests for CheckStrengthShearClass12."""

    def test_result_no_shear(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test result() returns True for no shear force."""
        v = 0
        calc = CheckStrengthShearClass12(heb_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert result.unity_check == 0
        assert result.factor_of_safety == float("inf")
        assert result.provided == 0.0
        assert calc.report()

    def test_result_shear_ok(self, heb_steel_cross_section: SteelCrossSection, heb_welded_steel_cross_section: SteelCrossSection) -> None:
        """Test result() for ok shear force.

        In this test, the shear force is slightly below the allowable value.
        The allowable value has been calculated based on the cross-section properties and material strength,
        using the default mesh settings for the finite element analysis in the Blueprints library.
        """
        v = 355 * 4.74 / 1.732 * 0.99
        calc = CheckStrengthShearClass12(heb_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99

        v = -v
        calc = CheckStrengthShearClass12(heb_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99

        v = 355 * 12.03 / 1.732 * 0.99
        calc = CheckStrengthShearClass12(heb_steel_cross_section, v, axis="Vy", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99

        # Test with welded fabrication method
        v = 355 * 2.882 / 1.732 * 0.99
        calc = CheckStrengthShearClass12(heb_welded_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99

    def test_result_shear_not_ok(self, heb_steel_cross_section: SteelCrossSection, heb_welded_steel_cross_section: SteelCrossSection) -> None:
        """Test result() for not ok shear force.

        In this test, the shear force is slightly above the allowable value.
        The allowable value has been calculated based on the cross-section properties and material strength,
        using the default mesh settings for the finite element analysis in the Blueprints library.
        """
        v = 355 * 4.74 / 1.732 * 1.01
        calc = CheckStrengthShearClass12(heb_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is False
        assert pytest.approx(result.unity_check, 0.005) == 1.01
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 1.01
        assert calc.report()

        v = 355 * 12.03 / 1.732 * 1.01
        calc = CheckStrengthShearClass12(heb_steel_cross_section, v, axis="Vy", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is False
        assert pytest.approx(result.unity_check, 0.005) == 1.01
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 1.01
        assert calc.report()

        # Test with welded fabrication method
        v = 355 * 2.882 / 1.732 * 1.01
        calc = CheckStrengthShearClass12(heb_welded_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is False
        assert pytest.approx(result.unity_check, 0.005) == 1.01
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 1.01

    def test_report_shear(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test report output for shear force."""
        v = 1
        calc = CheckStrengthShearClass12(heb_steel_cross_section, v, gamma_m0=1.0)
        assert calc.report()

    def test_check_wrong_profile(self, chs_steel_cross_section: SteelCrossSection) -> None:
        """Test check() raises TypeError for non-I-profile."""
        v = 1
        with pytest.raises(NotImplementedError):
            CheckStrengthShearClass12(chs_steel_cross_section, v, gamma_m0=1.0)

    def test_source_docs(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test source_docs() method."""
        n = 100
        calc = CheckStrengthShearClass12(heb_steel_cross_section, n, gamma_m0=1.0)
        docs = calc.source_docs()
        assert isinstance(docs, list)
        assert len(docs) == 1

    def test_rhs_profile(self, rhs_steel_cross_section: SteelCrossSection) -> None:
        """Test shear check for RHS profile."""
        a = 4324.0  # mm²
        fy = 355.0  # MPa
        b = 100.0  # mm
        h = 200.0  # mm

        v = 1.0  # kN,  arbitrary small value to trigger the check
        calc = CheckStrengthShearClass12(rhs_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert result.required == pytest.approx(fy / np.sqrt(3) * a * h / (b + h), rel=1e-3)

        calc = CheckStrengthShearClass12(rhs_steel_cross_section, v, axis="Vy", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert result.required == pytest.approx(fy / np.sqrt(3) * a * b / (b + h), rel=1e-3)

    def test_welded_rhs_profile(self, rhs_welded_steel_cross_section: SteelCrossSection) -> None:
        """Test shear check for RHS profile."""
        a = 4324.0  # mm²
        fy = 355.0  # MPa
        h = 200.0  # mm
        t = 8.0  # mm
        r_i = 12.0  # mm
        h_w = h - 2 * t - 2 * r_i
        eta = 1.0

        v = 1.0  # kN,  arbitrary small value to trigger the check
        calc = CheckStrengthShearClass12(rhs_welded_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert result.required == pytest.approx(fy / np.sqrt(3) * eta * 2 * h_w * t, rel=1e-3)

        calc = CheckStrengthShearClass12(rhs_welded_steel_cross_section, v, axis="Vy", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert result.required == pytest.approx(fy / np.sqrt(3) * (a - 2 * h_w * t), rel=1e-3)

    def test_custom_rhs_profile(self, rhs_custom_steel_cross_section: SteelCrossSection) -> None:
        """Test shear check for custom RHS profile."""
        v = 1.0  # kN, arbitrary small value to trigger the check
        calc = CheckStrengthShearClass12(rhs_custom_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        with pytest.raises(NotImplementedError):
            calc.result()

    def test_custom_no_fabrication_rhs_profile(self, rhs_custom_no_fabrication_steel_cross_section: SteelCrossSection) -> None:
        """Test shear check for custom RHS profile without specifying fabrication method."""
        v = 1.0  # kN, arbitrary small value to trigger the check
        calc = CheckStrengthShearClass12(rhs_custom_no_fabrication_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        with pytest.raises(ValueError, match=r"Fabrication method must be specified for shear area calculation."):
            calc.result()

    def test_invalid_rotation(self) -> None:
        """Test ValueError is raised for invalid rotation input."""
        steel_material = SteelMaterial(steel_class=SteelStrengthClass.S355)
        heb_300_profile = IProfile(
            rotation=50,
            top_flange_width=100,
            top_flange_thickness=10,
            bottom_flange_width=100,
            bottom_flange_thickness=10,
            total_height=500,
            web_thickness=40,
            top_radius=0,
            bottom_radius=0,
        )
        with pytest.raises(ValueError, match=r"The profile must be oriented with rotation=0 for plastic shear checks."):
            CheckStrengthShearClass12(
                steel_cross_section=SteelCrossSection(profile=heb_300_profile, material=steel_material), v=1, axis="Vy", gamma_m0=1.0
            )


class TestCheckStrengthShearClass34:
    """Tests for CheckStrengthShearClass34."""

    def test_result_none(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test report output for shear force."""
        v = 0
        calc = CheckStrengthShearClass34(heb_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert result.unity_check == 0
        assert result.factor_of_safety == float("inf")
        assert result.provided == 0.0
        assert calc.report()

        calc_without_section_props = CheckStrengthShearClass34(heb_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        assert calc == calc_without_section_props

    def test_result_ok(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test result() for ok shear force in Vz direction."""
        v = 1405 * 0.99
        calc = CheckStrengthShearClass34(heb_steel_cross_section, v, axis="Vy", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99
        assert calc.report()

        v = 607 * 0.99
        calc = CheckStrengthShearClass34(heb_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99

    def test_result_not_ok(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test result() for not ok shear force."""
        v = 1405 * 1.01
        calc = CheckStrengthShearClass34(heb_steel_cross_section, v, axis="Vy", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is False
        assert pytest.approx(result.unity_check, 0.005) == 1.01
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 1.01
        assert calc.report()

        v = 607 * 1.01
        calc = CheckStrengthShearClass34(heb_steel_cross_section, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is False
        assert pytest.approx(result.unity_check, 0.005) == 1.01
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 1.01

    def test_source_docs(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test source_docs() method."""
        n = 100
        calc = CheckStrengthShearClass34(heb_steel_cross_section, n, gamma_m0=1.0)
        docs = calc.source_docs()
        assert isinstance(docs, list)
        assert docs == ["EN 1993-1-1:2005"]
