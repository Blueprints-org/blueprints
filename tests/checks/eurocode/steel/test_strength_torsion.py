"""Tests for CheckStrengthStVenantTorsionClass1234 according to Eurocode 3."""

import pytest

from blueprints.checks.eurocode.steel.strength_torsion import CheckStrengthStVenantTorsionClass1234
from blueprints.structural_sections.steel.steel_cross_section import SteelCrossSection


class TestCheckStrengthStVenantTorsionClass1234Heb:
    """Tests for CheckStrengthStVenantTorsionClass1234, using a HEB300 (closed I-profile) cross-section."""

    def test_result_no_torsion(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test result() returns True for no torsion."""
        m_x = 0
        calc = CheckStrengthStVenantTorsionClass1234(heb_steel_cross_section, m_x, gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert result.unity_check == 0.0
        assert result.factor_of_safety == float("inf")
        assert result.provided == 0.0
        assert calc.report()

        calc_without_section_props = CheckStrengthStVenantTorsionClass1234(heb_steel_cross_section, m_x, gamma_m0=1.0)
        assert calc == calc_without_section_props

    def test_result_torsion_ok(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test result() for ok torsion load.

        In this test, the torsional moment is slightly below the allowable value.
        The allowable value has been calculated based on the cross-section properties and material strength,
        using the default mesh settings for the finite element analysis in the Blueprints library.
        """
        m_x = -12.6022 * 0.99
        calc = CheckStrengthStVenantTorsionClass1234(heb_steel_cross_section, m_x, gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99
        assert calc.report()

    def test_result_torsion_not_ok(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test result() for not ok torsion load.

        In this test, the torsional moment is slightly above the allowable value.
        The allowable value has been calculated based on the cross-section properties and material strength,
        using the default mesh settings for the finite element analysis in the Blueprints library.
        """
        m_x = 12.6022 * 1.01
        calc = CheckStrengthStVenantTorsionClass1234(heb_steel_cross_section, m_x, gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is False
        assert pytest.approx(result.unity_check, 0.005) == 1.01
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 1.01
        assert calc.report()

    def test_source_docs(self, heb_steel_cross_section: SteelCrossSection) -> None:
        """Test source_docs() method."""
        calc = CheckStrengthStVenantTorsionClass1234(heb_steel_cross_section, m_x=1, gamma_m0=1.0)
        docs = calc.source_docs()
        assert isinstance(docs, list)
        assert docs == ["EN 1993-1-1:2005"]


class TestCheckStrengthStVenantTorsionClass1234Unp:
    """Tests for CheckStrengthStVenantTorsionClass1234, using a UNP80 (open channel) cross-section."""

    def test_result_no_torsion(self, unp_steel_cross_section: SteelCrossSection) -> None:
        """Test result() returns True for no torsion."""
        m_x = 0
        calc = CheckStrengthStVenantTorsionClass1234(unp_steel_cross_section, m_x, gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert result.unity_check == 0.0
        assert result.factor_of_safety == float("inf")
        assert result.provided == 0.0
        assert calc.report()

        calc_without_section_props = CheckStrengthStVenantTorsionClass1234(unp_steel_cross_section, m_x, gamma_m0=1.0)
        assert calc == calc_without_section_props

    def test_result_torsion_ok(self, unp_steel_cross_section: SteelCrossSection) -> None:
        """Test result() for ok torsion load.

        In this test, the torsional moment is slightly below the allowable value.
        The allowable value has been calculated based on the cross-section properties and material strength,
        using the default mesh settings for the finite element analysis in the Blueprints library.
        """
        m_x = -0.3896 * 0.99
        calc = CheckStrengthStVenantTorsionClass1234(unp_steel_cross_section, m_x, gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is True
        assert pytest.approx(result.unity_check, 0.005) == 0.99
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 0.99
        assert calc.report()

    def test_result_torsion_not_ok(self, unp_steel_cross_section: SteelCrossSection) -> None:
        """Test result() for not ok torsion load.

        In this test, the torsional moment is slightly above the allowable value.
        The allowable value has been calculated based on the cross-section properties and material strength,
        using the default mesh settings for the finite element analysis in the Blueprints library.
        """
        m_x = 0.3896 * 1.01
        calc = CheckStrengthStVenantTorsionClass1234(unp_steel_cross_section, m_x, gamma_m0=1.0)
        result = calc.result()
        assert result.is_ok is False
        assert pytest.approx(result.unity_check, 0.005) == 1.01
        assert pytest.approx(result.factor_of_safety, 0.005) == 1 / 1.01
        assert calc.report()

    def test_source_docs(self, unp_steel_cross_section: SteelCrossSection) -> None:
        """Test source_docs() method."""
        calc = CheckStrengthStVenantTorsionClass1234(unp_steel_cross_section, m_x=1, gamma_m0=1.0)
        docs = calc.source_docs()
        assert isinstance(docs, list)
        assert docs == ["EN 1993-1-1:2005"]
