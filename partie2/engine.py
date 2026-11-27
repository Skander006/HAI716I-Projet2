import random

import rules


class Agent:
    def __init__(self, idx, color, mem_len=None, stubborn=False, pref=None):
        self.idx = idx
        self.color = color
        self.memory = []
        self.mem_len = mem_len
        self.stubborn = stubborn
        self.pref = pref


class Payoff:
    miss = -1

    def value(self, agent, color):
        return 1


def random_pairs(agents, rng):
    order = agents[:]
    rng.shuffle(order)
    return list(zip(order[0::2], order[1::2]))


def consensus(agents):
    return len({a.color for a in agents}) == 1


def simulate(rule, n, seed, max_rounds=2000, mem_len=None, stubborn=0.0, stubborn_color="B",
             mem_choices=None, reset=0.0, grid=False, asym=0.0, asym_high=2.0):
    if stubborn or mem_choices or grid or asym:
        raise NotImplementedError("modifications de l'étape 3 pas encore écrites")
    decide = rules.RULES[rule] if isinstance(rule, str) else rule
    rng = random.Random(seed)
    pay = Payoff()
    agents = [Agent(i, rng.choice("RB"), mem_len) for i in range(n)]
    init_red = sum(a.color == "R" for a in agents)
    total_gain = 0
    plays = 0
    rounds = 0
    while not consensus(agents) and rounds < max_rounds:
        rounds += 1
        for a, b in random_pairs(agents, rng):
            for me, other in ((a, b), (b, a)):
                gain = pay.value(me, me.color) if me.color == other.color else pay.miss
                rules.remember(me, (me.color, other.color, gain))
                total_gain += gain
                plays += 1
        new_colors = [decide(a, rng, pay) for a in agents]
        for a, c in zip(agents, new_colors):
            a.color = c
            rules.maybe_reset(a, rng, reset)
    converged = consensus(agents)
    return {
        "converged": converged,
        "rounds": rounds,
        "winner": agents[0].color if converged else None,
        "init_red": init_red,
        "final_red": sum(a.color == "R" for a in agents),
        "mean_gain": total_gain / plays if plays else 0.0,
    }
