from app.scoring import clamp

def test_clamp():
    assert clamp(-10) == 0
    assert clamp(50) == 50
    assert clamp(150) == 100
