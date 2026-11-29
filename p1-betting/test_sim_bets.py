import pytest
import numpy as np
from sim_bets import simulate_bets, simulate_one_path



f_vec = np.linspace(0, 1, 21)

def test_bigger_than_prob():
    rng = np.random.default_rng(0)
    with pytest.raises(ValueError):
        simulate_bets(2, 1, f_vec, 200, 100, rng)

def test_smaller_than_prob():
    rng = np.random.default_rng(1)
    with pytest.raises(ValueError):
        simulate_bets(-1, 1, f_vec, 200, 100, rng)

def test_zero_prob():
    rng = np.random.default_rng(2)
    result = simulate_bets(0, 1, .5, 10, 10, rng)
    assert result[:, -1] == pytest.approx((.5)**10)

def test_one_prob():
    rng = np.random.default_rng(3)
    result = simulate_bets(1, 1, 1, 10, 10, rng)
    assert result[:,-1] == pytest.approx(2**10)

def test_v1_v2_agree():
    rng_a = np.random.default_rng(4)
    rng_b = np.random.default_rng(4)
    sample = rng_a.random(10)
    result = simulate_bets(.5, 1, .8, 10, 1, rng_b).reshape(-1)
    assert list(result) == pytest.approx(simulate_one_path(.5, 1, .8, sample))



