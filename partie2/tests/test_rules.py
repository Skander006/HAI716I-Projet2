import random
import pytest
from engine import Agent, Payoff
from rules import simple_majority, cumulative_reward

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