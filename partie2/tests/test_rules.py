import random
import pytest
from engine import Agent, Payoff
from rules import simple_majority, cumulative_reward, probabilistic_imitation, weighted_majority, win_stay_lose_shift

#Tests pour la regle simple_majority

def test_simple_majority_red():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B", "R", -1),
        ("B", "R", -1),
        ("B", "B", 1)
    ]

    assert simple_majority(agent, rng, pay) == "R"

def test_simple_majority_blue():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B", "B", 1),
        ("B", "R", -1),
        ("B", "B", 1),
        ("B", "R", -1),
        ("B", "B", 1)
    ]

    assert simple_majority(agent, rng, pay) == "B"

def test_simple_majority_memoire_vide():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = []

    assert simple_majority(agent, rng, pay) == "B" #Sa propre couleur quand la memoire est vide


def test_simple_majority_memoire_illimitee():
    agent = Agent(idx = 0, color = "B")
    rng =  random.Random(42)
    pay = Payoff()
    agent.memory = (
        [("B","R", -1)] * 500000+
        [("B","B",1)] *120000
    )

    assert simple_majority(agent, rng, pay) == "R" #Fonctionnement normal

def test_simple_majority_egalite_couleur():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B", "R", -1),
        ("B", "B", 1),
        ("B", "B", 1),
        ("B", "R", -1)
    ]
    assert simple_majority(agent, rng, pay) == "B" #en cas d'egalite il doit retourner sa couleur

def test_simple_majority_couleur_invalide():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B", "R", -1),
        ("B", "B", 1),
        ("B", "J",-1)
    ]
    with pytest.raises(ValueError):
        simple_majority(agent, rng, pay)

#Tests pour la regle cumulative_reward

def test_cumulative_reward_red():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B", "R", -1),
        ("B", "R", -1),
        ("B", "B", 1)
    ]

    assert cumulative_reward(agent, rng, pay) == "R"

def test_cumulative_reward_blue():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B", "R",-1),
        ("B", "B", 1),
        ("B", "B", 1)
    ]

    assert cumulative_reward(agent, rng, pay) == "B"

def test_cumulative_reward_memoire_vide():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = []

    assert cumulative_reward(agent, rng, pay) == "B"

def test_cumulative_reward_memoire_illimitee():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = (
        [("B", "R", -1)] * 5000
        + [("B", "B", 1)] * 2500
    )
    assert cumulative_reward(agent, rng, pay) == "R"

def test_cumulative_reward_egalite_couleur():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B", "B", 1),
        ("B", "R", -1),
        ("B", "R", -1),
        ("B", "B", 1)
    ]

    assert cumulative_reward(agent, rng, pay) == "B"

def test_cumulative_reward_couleur_invalide():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B", "B", 1),
        ("B", "R", -1),
        ("B", "R", -1),
        ("J", "B", -1)
    ]

    with pytest.raises(ValueError):
        cumulative_reward(agent, rng, pay)


#Tests des nouvelles regles
#probabilistic imitation

def test_probabilistic_imitation_changement_plus_possible():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(1)
    pay = Payoff()

    agent.memory = [
        ("B", "R", -1),
        ("B", "R", -1),
        ("B", "R", -1),
        ("B", "R", -1),
        ("B", "R", -1)
    ]

    assert probabilistic_imitation(agent, rng, pay) == "R"

def test_probabilistic_imitation_changement_pas_possible():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(1)
    pay = Payoff()

    agent.memory = [
        ("B", "B", 1),
        ("B", "B", 1),
        ("B", "B", 1),
        ("B", "B", 1),
        ("B", "B", 1)
    ]

    assert probabilistic_imitation(agent, rng, pay) == "B"

def test_probabilistic_imitation_memoire_vide():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(1)
    pay = Payoff()

    agent.memory = []
    assert probabilistic_imitation(agent, rng, pay) == "B"

def test_probabilistic_imitation_memoire_illimitee():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(1)
    pay = Payoff()

    agent.memory = (
        [("B", "R", -1)] * 800000
    )
    assert probabilistic_imitation(agent, rng, pay) == "R"

def test_probabilitic_imitation_changement_possible():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(1)
    pay = Payoff()

    agent.memory = (
            [("B", "R", -1)] * 800000 +
            [("B","B", 1)]
    )
    assert probabilistic_imitation(agent, rng, pay) == "B"

def test_probabilistic_imitation_defaite_sans_changement():
    agent = Agent(idx=0, color="B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [("B", "R", -1)]

    assert probabilistic_imitation(agent, rng, pay) == "B"

#Tests de la regle weighted majority
def test_weighted_majority_red():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B", "B", 1),
        ("B", "B", 1),
        ("B", "B", 1),
        ("B", "B", 1),
        ("B", "R", -1),
        ("B", "R", -1)
    ]
    assert weighted_majority(agent, rng, pay) == "R"

def test_weighted_majority_blue():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B", "R", -1),
        ("B", "R", -1),
        ("B", "R", -1),
        ("B", "R", -1),
        ("B", "B", 1),
        ("B", "B", 1)
    ]
    assert weighted_majority(agent, rng, pay) == "B"

def test_weighted_majority_memoire_libre():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = []

    assert weighted_majority(agent, rng, pay) == "B"

def test_weighted_majority_memoire_illimitee():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = (
        [("B","B", 1)] * 14000 +
        [("B", "R", -1)] * 5000
    )

    assert weighted_majority(agent, rng, pay) == "R"

def test_weighted_majority_fausse_couleur():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B","B", 1),
        ("B","B", 1),
        ("B","J", -1),
        ("B", "R", -1)
    ]

    with pytest.raises(ValueError):
        weighted_majority(agent, rng, pay)

#Tests de la regle win stay lose shift
def test_win_stay_lose_shift_red():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B", "B", 1),
        ("B", "R", -1)
    ]
    assert win_stay_lose_shift(agent, rng, pay) == "R"

def test_win_stay_lose_shift_blue():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = [
        ("B", "B", 1),
        ("B", "B", 1)
    ]
    assert win_stay_lose_shift(agent, rng, pay) == "B"

def test_win_stay_lose_shift_memoire_vide():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = []
    assert win_stay_lose_shift(agent, rng, pay) == "B"

def test_win_stay_lose_shift_memoire_illimitee():
    agent = Agent(idx = 0, color = "B")
    rng = random.Random(42)
    pay = Payoff()

    agent.memory = (
        [("B", "B",1)] * 1000000 +
        [("B", "R", -1)]
    )
    assert win_stay_lose_shift(agent, rng, pay) == "R"

