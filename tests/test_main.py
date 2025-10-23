from app.main import transform, mean

def test_transform_basic():
    data = [0, 10, 20]
    out = transform(data)
    assert out == [0.0, 0.5, 1.0]

def test_transform_empty():
    assert transform([]) == []

def test_transform_constant():
    assert transform([5, 5, 5]) == [0.0, 0.0, 0.0]

def test_mean():
    assert mean([1, 2, 3, 4]) == 2.5
    assert mean([]) == 0.0
