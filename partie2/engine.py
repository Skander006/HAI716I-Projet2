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

    def __init__(self, high=2.0):
        self.high = high

    def value(self, agent, color):
        return self.high if agent.pref == color else 1


def random_pairs(agents, rng):
    order = agents[:]
    rng.shuffle(order)
    return list(zip(order[0::2], order[1::2]))


def grid_side(n):
    side = int(round(n ** 0.5))
    if side * side != n:
        raise ValueError(f"grille : n doit être un carré parfait (reçu {n})")
    return side


def neighbours(i, side):
    r, c = divmod(i, side)
    return [((r - 1) % side) * side + c, ((r + 1) % side) * side + c,
            r * side + (c - 1) % side, r * side + (c + 1) % side]


def grid_pairs(agents, rng):
    side = grid_side(len(agents))
    order = list(range(len(agents)))
    rng.shuffle(order)
    free = [True] * len(agents)
    pairs = []
    for i in order:
        if not free[i]:
            continue
        options = [j for j in neighbours(i, side) if free[j] and j != i]
        if not options:
            continue
        j = rng.choice(options)
        free[i] = free[j] = False
        pairs.append((agents[i], agents[j]))
    return pairs


def make_agents(n, rng, mem_len, stubborn, stubborn_color, mem_choices, asym):
    agents = [Agent(i, rng.choice("RB"), mem_len) for i in range(n)]
    if mem_choices:
        for a in agents:
            a.mem_len = rng.choice(mem_choices)
    if stubborn:
        for a in rng.sample(agents, int(round(stubborn * n))):
            a.stubborn = True
            a.color = stubborn_color
    if asym:
        reds = set(a.idx for a in rng.sample(agents, int(round(asym * n))))
        for a in agents:
            a.pref = "R" if a.idx in reds else "B"
    return agents


def consensus(agents):
    return len({a.color for a in agents}) == 1


def simulate(rule, n, seed, max_rounds=2000, mem_len=None, stubborn=0.0, stubborn_color="B",
             mem_choices=None, reset=0.0, grid=False, asym=0.0, asym_high=2.0):
    decide = rules.RULES[rule] if isinstance(rule, str) else rule
    rng = random.Random(seed)
    pay = Payoff(asym_high)
    agents = make_agents(n, rng, mem_len, stubborn, stubborn_color, mem_choices, asym)
    pairing = grid_pairs if grid else random_pairs
    init_red = sum(a.color == "R" for a in agents)
    history = [init_red]
    total_gain = 0
    plays = 0
    rounds = 0
    while not consensus(agents) and rounds < max_rounds:
        rounds += 1
        for a, b in pairing(agents, rng):
            for me, other in ((a, b), (b, a)):
                gain = pay.value(me, me.color) if me.color == other.color else pay.miss
                rules.remember(me, (me.color, other.color, gain))
                total_gain += gain
                plays += 1
        new_colors = [decide(a, rng, pay) for a in agents]
        for a, c in zip(agents, new_colors):
            if not a.stubborn:
                a.color = c
            rules.maybe_reset(a, rng, reset)
        history.append(sum(a.color == "R" for a in agents))
    converged = consensus(agents)
    return {
        "converged": converged,
        "rounds": rounds,
        "winner": agents[0].color if converged else None,
        "init_red": init_red,
        "final_red": sum(a.color == "R" for a in agents),
        "mean_gain": total_gain / plays if plays else 0.0,
        "history": history,
        "colors": "".join(a.color for a in agents),
    }


def summarize(results):
    done = [r for r in results if r["converged"]]
    red = sum(r["winner"] == "R" for r in done)
    ties = [r for r in done if r["init_red"] * 2 == r["n"]]
    majority = sum(r["winner"] == ("R" if r["init_red"] * 2 > r["n"] else "B")
                   for r in done if r["init_red"] * 2 != r["n"])
    return {
        "parties": len(results),
        "converge": len(done),
        "tours_moyens": sum(r["rounds"] for r in done) / len(done) if done else None,
        "rouge_gagne": red,
        "bleu_gagne": len(done) - red,
        "majorite_initiale_gagne": majority,
        "egalites_initiales": len(ties),
    }


def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description="Jeu du tee-shirt")
    parser.add_argument("--rule", default="keep", choices=sorted(rules.RULES))
    parser.add_argument("--n", type=int, default=100)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--seeds", type=int, default=1)
    parser.add_argument("--max-rounds", type=int, default=2000)
    parser.add_argument("--mem-len", type=int, default=None)
    parser.add_argument("--mem-choices", type=int, nargs="+", default=None)
    parser.add_argument("--reset", type=float, default=0.0)
    parser.add_argument("--stubborn", type=float, default=0.0)
    parser.add_argument("--stubborn-color", default="B", choices=["R", "B"])
    parser.add_argument("--grid", action="store_true")
    parser.add_argument("--asym", type=float, default=0.0)
    parser.add_argument("--asym-high", type=float, default=2.0)
    parser.add_argument("--trace", action="store_true")
    args = parser.parse_args(argv)
    results = []
    for s in range(args.seed, args.seed + args.seeds):
        r = simulate(args.rule, args.n, s, max_rounds=args.max_rounds, mem_len=args.mem_len,
                     stubborn=args.stubborn, stubborn_color=args.stubborn_color,
                     mem_choices=args.mem_choices, reset=args.reset, grid=args.grid,
                     asym=args.asym, asym_high=args.asym_high)
        r["n"] = args.n
        results.append(r)
        if args.seeds == 1:
            if args.trace:
                for t, red in enumerate(r["history"]):
                    print(f"tour {t:4d} : {red:4d} rouges / {args.n - red:4d} bleus")
            print(f"règle={args.rule} n={args.n} graine={s} convergé={r['converged']} "
                  f"tours={r['rounds']} gagnant={r['winner']} rouges au départ={r['init_red']} "
                  f"gain moyen={r['mean_gain']:.3f}")
    if args.seeds > 1:
        res = summarize(results)
        print(f"règle={args.rule} n={args.n} graines={args.seed}..{args.seed + args.seeds - 1} "
              f"max={args.max_rounds}")
        for k, v in res.items():
            print(f"  {k} : {v:.1f}" if isinstance(v, float) else f"  {k} : {v}")
    return results


if __name__ == "__main__":
    main()
