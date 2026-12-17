import pytest
from project import evaluate_air_quality, get_coordinates, generate_single_report

def test_evaluate_air_quality():
    status, advice = evaluate_air_quality(8.5)
    assert status == "Good"
    assert "clean" in advice

    status, _ = evaluate_air_quality(25.0)
    assert status == "Moderate"

    status, _ = evaluate_air_quality(45.0)
    assert status == "Unhealthy for Sensitive Groups"

    status, advice = evaluate_air_quality(85.0)
    assert status == "Unhealthy"
    assert "mask" in advice

def test_get_coordinates_invalid():
    with pytest.raises(ValueError):
        get_coordinates("")
    with pytest.raises(ValueError):
        get_coordinates("   ")
    with pytest.raises(ValueError):
        get_coordinates("InvalidCityNameXYZ12345")

def test_generate_single_report():
    report = generate_single_report("Dhaka")
    assert "Dhaka" in report
    assert "Temperature" in report
    assert "PM2.5 Level" in report
