import sys, os, pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import units

def test_soy_bushels_to_tonnes():
    assert units.bushels_to_tonnes(1000, "soy") == pytest.approx(27.2155, rel=1e-4)

def test_roundtrip_corn():
    t = units.bushels_to_tonnes(500, "corn")
    assert units.tonnes_to_bushels(t, "corn") == pytest.approx(500, rel=1e-9)

def test_cents_to_usd_tonne_soy():
    # 1000 cents/bu = $10/bu; 1 tonne = 36.7437 bu -> $367.437/t
    assert units.cents_per_bushel_to_usd_per_tonne(1000, "soy") == pytest.approx(367.437, rel=1e-3)

def test_unknown_crop():
    with pytest.raises((KeyError, ValueError)):
        units.bushels_to_tonnes(1, "rice")
