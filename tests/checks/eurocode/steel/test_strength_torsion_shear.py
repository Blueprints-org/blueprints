"""Tests for torsion with shear strength according to Eurocode 3."""

import pytest

from blueprints.checks.eurocode.steel.strength_torsion_shear import CheckStrengthTorsionShearClass12, CheckStrengthTorsionShearClass34
from blueprints.structural_sections.steel.steel_cross_section import SteelCrossSection


class TestCheckStrengthTorsionShearClass12:
    """Tests for CheckStrengthTorsionShearClass12, using St. Venant torsion, for class 1 and 2 I-profiles."""

    def test_result_no_shear(
        self,
        heb_steel_cross_section: SteelCrossSection,
    ) -> None:
        """Test result() returns True for no shear force."""
        v = 0
        m_x = 1
        calc = CheckStrengthTorsionShearClass12(heb_steel_cross_section, m_x, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert result.unity_check == 0
        assert result.factor_of_safety == float("inf")
        assert result.provided == 0.0
        assert calc.report()

    def test_result_no_torsion(
        self,
        heb_steel_cross_section: SteelCrossSection,
    ) -> None:
        """Test result() returns True for no torsional moment."""
        m_x = 0
        v = 1
        calc = CheckStrengthTorsionShearClass12(heb_steel_cross_section, m_x, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert result.unity_check == 0
        assert result.factor_of_safety == float("inf")
        assert result.provided == 0.0
        assert calc.report()

    def test_result_shear_ok(
        self,
        heb_steel_cross_section: SteelCrossSection,
    ) -> None:
        """Test result() for ok shear force.

        In this test, the shear force is slightly below the allowable value.
        The allowable value has been calculated based on the cross-section properties and material strength,
        using the default mesh settings for the finite element analysis in the Blueprints library.
        """
        v = 585.023 * 0.99
        m_x = 10
        calc = CheckStrengthTorsionShearClass12(heb_steel_cross_section, m_x, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99
        assert calc.report()

        v = -v
        calc = CheckStrengthTorsionShearClass12(heb_steel_cross_section, m_x, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99

        v = 1482.833 * 0.99
        calc = CheckStrengthTorsionShearClass12(heb_steel_cross_section, m_x, v, axis="Vy", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99

        v = 355.277 * 0.99
        object.__setattr__(heb_steel_cross_section, "fabrication_method", "welded")
        calc = CheckStrengthTorsionShearClass12(heb_steel_cross_section, m_x, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99

    def test_result_shear_not_ok(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test result() for not ok shear force.

        In this test, the shear force is slightly above the allowable value.
        The allowable value has been calculated based on the cross-section properties and material strength,
        using the default mesh settings for the finite element analysis in the Blueprints library.
        """
        object.__setattr__(heb_steel_cross_section, "fabrication_method", "hot-rolled")
        v = 585.023 * 1.01
        m_x = 10
        calc = CheckStrengthTorsionShearClass12(heb_steel_cross_section, m_x, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is False
        assert pytest.approx(result.unity_check, 0.005) == 1.01
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 1.01
        assert calc.report()

        v = 1482.833 * 1.01
        calc = CheckStrengthTorsionShearClass12(heb_steel_cross_section, m_x, v, axis="Vy", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is False
        assert pytest.approx(result.unity_check, 0.005) == 1.01
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 1.01

        v = 355.277 * 1.01
        object.__setattr__(heb_steel_cross_section, "fabrication_method", "welded")
        calc = CheckStrengthTorsionShearClass12(heb_steel_cross_section, m_x, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is False
        assert pytest.approx(result.unity_check, 0.005) == 1.01
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 1.01

    def test_check_wrong_profile(self, chs_steel_cross_section: SteelCrossSection) -> None:
        """Test check() raises NotImplementedError for non-I-profile."""
        with pytest.raises(NotImplementedError):
            CheckStrengthTorsionShearClass12(chs_steel_cross_section, m_x=10, v=1, gamma_m0=1.0)

    def test_source_docs(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test source_docs() method."""
        calc = CheckStrengthTorsionShearClass12(heb_steel_cross_section, m_x=10, v=1, gamma_m0=1.0)
        docs = calc.source_docs()
        assert isinstance(docs, list)
        assert docs == ["EN 1993-1-1:2005"]


class TestCheckStrengthTorsionShearClass34:
    """Tests for TestCheckStrengthTorsionShearClass34, using St. Venant torsion, for class 3 and 4."""

    def test_result_no_shear(
        self,
        heb_steel_cross_section: SteelCrossSection,
    ) -> None:
        """Test result() returns True for no shear force."""
        v = 0
        m_x = 1
        calc = CheckStrengthTorsionShearClass34(heb_steel_cross_section, m_x, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert result.unity_check == 0
        assert result.factor_of_safety == float("inf")
        assert result.provided == 0.0
        assert calc.report()

    def test_result_no_torsion(
        self,
        heb_steel_cross_section: SteelCrossSection,
    ) -> None:
        """Test result() returns True for no torsional moment."""
        m_x = 0
        v = 1
        calc = CheckStrengthTorsionShearClass34(heb_steel_cross_section, m_x, v, axis="Vz", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert result.unity_check == 0
        assert result.factor_of_safety == float("inf")
        assert result.provided == 0.0
        assert calc.report()

    def test_result_ok(
        self,
        heb_steel_cross_section: SteelCrossSection,
    ) -> None:
        """Test result() for ok shear force in Vy direction.

        In this test, the shear force and torsional moment are both slightly below the allowable values.
        The allowable values have been calculated based on the cross-section properties and material strength,
        using the default mesh settings for the finite element analysis in the Blueprints library.
        """
        v = 699 * 0.99
        m_x = 7.75 * 0.99
        calc = CheckStrengthTorsionShearClass34(heb_steel_cross_section, m_x, v, axis="Vy", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99
        assert calc.report()

    def test_result_not_ok(
        self,
        heb_steel_cross_section: SteelCrossSection,
    ) -> None:
        """Test result() for not ok shear force.

        In this test, the shear force and torsional moment are both slightly above the allowable values.
        The allowable values have been calculated based on the cross-section properties and material strength,
        using the default mesh settings for the finite element analysis in the Blueprints library.
        """
        v = 699 * 1.01
        m_x = 7.75 * 1.01
        calc = CheckStrengthTorsionShearClass34(heb_steel_cross_section, m_x, v, axis="Vy", gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is False
        assert pytest.approx(result.unity_check, 0.005) == 1.01
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 1.01
        assert calc.report()

    def test_source_docs(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test source_docs() method."""
        calc = CheckStrengthTorsionShearClass34(heb_steel_cross_section, m_x=10, v=1, gamma_m0=1.0)
        docs = calc.source_docs()
        assert isinstance(docs, list)
        assert docs == ["EN 1993-1-1:2005"]
