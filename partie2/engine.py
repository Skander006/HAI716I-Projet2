import random
import math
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

    def __init__(self, asym_high=2.0):
        self.asym_high = asym_high

    def value(self, agent, color):
        if agent.pref == color:
            return self.asym_high

        return 1


def random_pairs(agents, rng):
    order = agents[:]
    rng.shuffle(order)
    return list(zip(order[0::2], order[1::2]))

def grid_pairs(agents, rng):
    n = len(agents)
    size = math.isqrt(n)
    if size * size != n:
        raise ValueError("Le nombre d'agents doit être un carré parfait")
    order = agents[:]
    rng.shuffle(order)
    available = {a.idx for a in agents}
    agents_by_id = {a.idx: a for a in agents}
    pairs = []
    for agent in order:
        if agent.idx not in available:
            continue
        row, col = divmod(agent.idx, size)
        neighbors = [
            ((row - 1) % size) * size + col,
            ((row + 1) % size) * size + col,
            row * size + (col - 1) % size,
            row * size + (col + 1) % size
        ]
        free_neighbors = [idx for idx in dict.fromkeys(neighbors)if idx in available and idx != agent.idx]
        if not free_neighbors:
            continue
        neighbor_id = rng.choice(free_neighbors)
        neighbor = agents_by_id[neighbor_id]
        pairs.append((agent, neighbor))
        available.remove(agent.idx)
        available.remove(neighbor_id)
    return pairs

def consensus(agents):
    return len({a.color for a in agents}) == 1


def simulate(rule, n, seed, max_rounds=2000, mem_len=None, stubborn=0.0, stubborn_color="B",mem_choices=None, reset=0.0, grid=False, asym=0.0, asym_high=2.0):
    decide = rules.RULES[rule] if isinstance(rule, str) else rule
    rng = random.Random(seed)
    pay = Payoff(asym_high)
    agents = [Agent(i, rng.choice("RB"), mem_len) for i in range(n)]
    if not 0 <= asym <= 1:
        raise ValueError("La proportion doit être comprise entre 0 et 1")
    if asym > 0:
        pref_rng = random.Random(seed + 1000000)
        red_count = round(n * asym)
        red_agents = set(pref_rng.sample(range(n), red_count))
        for agent in agents:
            agent.pref = "R" if agent.idx in red_agents else "B"
    if stubborn > 0:
        stubborn_count = int(n * stubborn)
        stubborn_agents = rng.sample(agents, stubborn_count)
        for agent in stubborn_agents:
            agent.stubborn = True
            agent.color = stubborn_color
    init_red = sum(a.color == "R" for a in agents)
    history = [init_red]
    total_gain = 0
    plays = 0
    rounds = 0
    while not consensus(agents) and rounds < max_rounds:
        rounds += 1
        pairs = (grid_pairs(agents, rng) if grid else random_pairs(agents, rng))
        played = set()
        for a, b in pairs:
            played.add(a.idx)
            played.add(b.idx)
            for me, other in ((a, b), (b, a)):
                gain = (pay.value(me, me.color) if me.color == other.color else pay.miss)
                rules.remember(me,(me.color, other.color, gain))
                total_gain += gain
                plays += 1
        new_colors = [
            a.color
            if a.stubborn or a.idx not in played
            else decide(a, rng, pay)
            for a in agents
        ]
        for a, c in zip(agents, new_colors):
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
        "preference_satisfaction": sum(a.color == a.pref for a in agents) / n if asym > 0 else None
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
    parser.add_argument("--trace", action="store_true")
    parser.add_argument("--grid", action="store_true")
    parser.add_argument("--asym", type=float, default=0.0)
    parser.add_argument("--asym-high", type=float, default=2.0)
    args = parser.parse_args(argv)
    results = []
    for s in range(args.seed, args.seed + args.seeds):
        r = simulate(args.rule, args.n, s, max_rounds=args.max_rounds, mem_len=args.mem_len, grid=args.grid, asym=args.asym, asym_high=args.asym_high)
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


