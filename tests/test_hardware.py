import os
from qlab import hardware


def test_save_and_load_roundtrip(tmp_path, monkeypatch):
    monkeypatch.setenv("QLAB_HARDWARE_DIR", str(tmp_path))
    payload = {"backend": "test", "counts": [{"00": 3, "11": 5}]}
    hardware.save("unit_test", payload)
    assert hardware.load("unit_test") == payload
    assert "unit_test" in hardware.available()
    assert hardware.load("missing") is None
