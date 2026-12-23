from app_model.earthquake import Earthquake


def test_magnitude_5_is_strong():
    quake = Earthquake("Test place", "earthquake", 5.0)
    assert quake.is_strong()

def test_magnitude_4_9_is_not_strong():
    quake = Earthquake("Test place", "earthquake", 4.9)
    assert not quake.is_strong()