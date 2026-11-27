import os
import random
import sys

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
