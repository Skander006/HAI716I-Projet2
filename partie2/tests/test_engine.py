import os
import random
import sys
import pytest
from engine import Agent, grid_pairs, simulate, Payoff

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import engine
import rules
from engine import Agent, random_pairs, simulate


def copy_partner(agent, rng, pay):
    return agent.memory[-1][1] if agent.memory else agent.color


def copy_partner_half(agent, rng, pay):
    if agent.memory and agent.memory[-1][2] < 0 and rng.random() < 0.5:
        return agent.memory[-1][1]
    return agent.color


def test_copier_toujours_ne_change_pas_le_nombre_de_rouges():
    r = simulate(copy_partner, 40, 5, max_rounds=200)
    assert not r["converged"]
    assert set(r["history"]) == {r["init_red"]}


def test_meme_graine_meme_partie():
    assert simulate(copy_partner, 50, 7) == simulate(copy_partner, 50, 7)


def test_graines_differentes_parties_differentes():
    assert simulate("keep", 50, 1)["init_red"] != simulate("keep", 50, 2)["init_red"] or \
        simulate(copy_partner, 50, 1)["history"] != simulate(copy_partner, 50, 2)["history"]


def test_chaque_agent_joue_au_plus_une_fois_par_tour():
    agents = [Agent(i, "R") for i in range(11)]
    pairs = random_pairs(agents, random.Random(0))
    joueurs = [a.idx for p in pairs for a in p]
    assert len(joueurs) == len(set(joueurs)) == 10


def test_gains_symetriques():
    seen = []

    def spy(agent, rng, pay):
        seen.extend(agent.memory)
        return agent.color

    simulate(spy, 20, 3, max_rounds=1)
    assert seen
    for me, other, gain in seen:
        assert gain == (1 if me == other else -1)


def test_consensus_au_depart_zero_tour():
    def all_red(agent, rng, pay):
        return "R"

    r = simulate(all_red, 30, 0, max_rounds=5)
    assert r["converged"] and r["winner"] == "R" and r["final_red"] == 30


def test_consensus_reste_stable():
    r = simulate(copy_partner_half, 40, 5, max_rounds=5000)
    assert r["converged"]
    assert r["history"][-1] in (0, 40)


def test_max_rounds_respecte():
    r = simulate("keep", 20, 0, max_rounds=50)
    assert not r["converged"] and r["rounds"] == 50 and r["winner"] is None


def test_regle_ne_voit_que_son_agent():
    vus = []

    def check(agent, rng, pay):
        vus.append(type(agent).__name__)
        return agent.color

    simulate(check, 10, 0, max_rounds=3)
    assert set(vus) == {"Agent"}


def test_memoire_coupee():
    a = Agent(0, "R", mem_len=2)
    for e in (1, 2, 3):
        rules.remember(a, e)
    assert a.memory == [2, 3]


def test_grid_pairs_unique_agents():
    agents = [Agent(i, "R") for i in range(100)]

    pairs = grid_pairs(agents, random.Random(42))

    ids = [
        agent.idx
        for pair in pairs
        for agent in pair
    ]

    assert len(ids) == len(set(ids))


def test_grid_pairs_neighbors():
    size = 10
    agents = [Agent(i, "R") for i in range(100)]

    pairs = grid_pairs(agents, random.Random(42))

    for a, b in pairs:
        row_a, col_a = divmod(a.idx, size)
        row_b, col_b = divmod(b.idx, size)

        dr = abs(row_a - row_b)
        dc = abs(col_a - col_b)

        dr = min(dr, size - dr)
        dc = min(dc, size - dc)

        assert dr + dc == 1

def test_grid_pairs_invalid_population():
    agents = [Agent(i, "R") for i in range(50)]

    with pytest.raises(ValueError):
        grid_pairs(agents, random.Random(42))

def test_grid_reproducibility():
    result1 = simulate(
        "simple_majority", 100, 42,
        mem_len=10, grid=True
    )

    result2 = simulate(
        "simple_majority", 100, 42,
        mem_len=10, grid=True
    )

    assert result1 == result2


def test_grid_wsls_invariant():
    result = simulate(
        "win_stay_lose_shift",
        100,
        42,
        max_rounds=100,
        mem_len=10,
        grid=True
    )

    assert all(
        red == result["init_red"]
        for red in result["history"]
    )

def test_grid_unpaired_agent():
    agents = [Agent(i, "R") for i in range(9)]

    pairs = grid_pairs(agents, random.Random(42))

    assert len(pairs) <= 4
    played = {
        agent.idx
        for pair in pairs
        for agent in pair
    }
    assert len(played) < len(agents)

def test_asymmetric_payoff():
    pay = Payoff(asym_high=2.0)
    agent = Agent(0, "R", pref="R")
    assert pay.value(agent, "R") == 2
    assert pay.value(agent, "B") == 1
    assert pay.miss == -1

def test_asymmetric_different_preferences():
    pay = Payoff()
    a = Agent(0, "R", pref="R")
    b = Agent(1, "R", pref="B")
    assert pay.value(a, "R") == 2
    assert pay.value(b, "R") == 1


def test_asymmetric_no_preference():
    pay = Payoff()
    agent = Agent(0, "R", pref=None)
    assert pay.value(agent, "R") == 1
    assert pay.value(agent, "B") == 1

@pytest.mark.parametrize("rule", ["simple_majority","weighted_majority","probabilistic_imitation","win_stay_lose_shift"])
def test_asymmetric_rule_independence(rule):
    symmetric = simulate(rule, 100, 42, mem_len=10,max_rounds=500)
    asymmetric = simulate(rule, 100, 42, mem_len=10, max_rounds=500, asym=0.9)
    assert symmetric["history"] == asymmetric["history"]
    assert symmetric["rounds"] == asymmetric["rounds"]
    assert symmetric["winner"] == asymmetric["winner"]


def test_asymmetric_reproducibility():
    r1 = simulate("cumulative_reward", 100, 42, mem_len=10, asym=0.9)
    r2 = simulate("cumulative_reward", 100, 42, mem_len=10, asym=0.9)
    assert r1 == r2

def test_asymmetric_satisfaction():
    result = simulate("cumulative_reward", 100, 42, mem_len=10, asym=0.9)
    satisfaction = result["preference_satisfaction"]
    assert 0 <= satisfaction <= 1
    if result["winner"] == "R":
        assert satisfaction == pytest.approx(0.9)
    elif result["winner"] == "B":
        assert satisfaction == pytest.approx(0.1)

def test_asymmetric_invalid_proportion():
    with pytest.raises(ValueError):
        simulate("simple_majority", 100, 42,asym=1.5)

