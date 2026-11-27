import argparse
import csv
import os

import rules
from engine import simulate, summarize

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results", "moteur")
FIGURES = os.path.join(HERE, "figures", "moteur")
FIELDS = ["rule", "config", "n", "seed", "converged", "rounds", "winner", "init_red", "final_red", "mean_gain"]


def run(rule, ns, seeds, first_seed, max_rounds, mem_len=None, config="melange", **opts):
    rows = []
    for n in ns:
        for s in range(first_seed, first_seed + seeds):
            r = simulate(rule, n, s, max_rounds=max_rounds, mem_len=mem_len, **opts)
            r.update(rule=rule, n=n, seed=s, config=config)
            rows.append(r)
    return rows


def save_csv(rows, name):
    os.makedirs(RESULTS, exist_ok=True)
    path = os.path.join(RESULTS, name + ".csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    return path


def table_par_n(rows):
    lignes = []
    for n in sorted({r["n"] for r in rows}):
        res = summarize([r for r in rows if r["n"] == n])
        lignes.append((n, res))
    return lignes


def exp_couleur(args):
    rows = run(args.rule, [args.n], args.seeds, args.seed, args.max_rounds, args.mem_len)
    res = summarize(rows)
    nom = f"couleur_{args.rule}_n{args.n}"
    path = save_csv(rows, nom)
    print(f"Quelle couleur gagne ? règle={args.rule} n={args.n} graines={args.seed}..{args.seed + args.seeds - 1}")
    for k, v in res.items():
        print(f"  {k} : {v:.1f}" if isinstance(v, float) else f"  {k} : {v}")
    sans_egalite = res["converge"] - res["egalites_initiales"]
    if sans_egalite:
        print(f"  la majorité de départ gagne dans {100 * res['majorite_initiale_gagne'] / sans_egalite:.1f} % "
              f"des parties sans égalité au départ")
    print(f"  CSV : {os.path.relpath(path, HERE)}")
    if not args.no_plot:
        plot_couleur(rows, res, nom)


def exp_taille(args):
    rows = run(args.rule, args.ns, args.seeds, args.seed, args.max_rounds, args.mem_len)
    nom = f"taille_{args.rule}"
    path = save_csv(rows, nom)
    print(f"Temps de convergence selon N : règle={args.rule} graines={args.seed}..{args.seed + args.seeds - 1} "
          f"max={args.max_rounds}")
    print(f"  {'N':>5} | {'convergées':>10} | {'tours moyens':>12} | {'rouge':>5} | {'bleu':>5}")
    for n, res in table_par_n(rows):
        tm = f"{res['tours_moyens']:.1f}" if res["tours_moyens"] is not None else "-"
        print(f"  {n:>5} | {res['converge']:>4}/{res['parties']:<5} | {tm:>12} | "
              f"{res['rouge_gagne']:>5} | {res['bleu_gagne']:>5}")
    print(f"  CSV : {os.path.relpath(path, HERE)}")
    if not args.no_plot:
        plot_taille(rows, nom)


def exp_voisinage(args):
    rows = []
    for n in args.ns:
        rows += run(args.rule, [n], args.seeds, args.seed, args.max_rounds, args.mem_len, config="melange")
        rows += run(args.rule, [n], args.seeds, args.seed, args.max_rounds, args.mem_len, config="grille",
                    grid=True)
    nom = f"voisinage_{args.rule}"
    path = save_csv(rows, nom)
    print(f"Voisinage : mélange vs grille, règle={args.rule} graines={args.seed}..{args.seed + args.seeds - 1} "
          f"max={args.max_rounds}")
    print(f"  {'N':>5} | {'config':>7} | {'convergées':>10} | {'tours moyens':>12}")
    for n in args.ns:
        for config in ("melange", "grille"):
            res = summarize([r for r in rows if r["n"] == n and r["config"] == config])
            tm = f"{res['tours_moyens']:.1f}" if res["tours_moyens"] is not None else "-"
            print(f"  {n:>5} | {config:>7} | {res['converge']:>4}/{res['parties']:<5} | {tm:>12}")
    print(f"  CSV : {os.path.relpath(path, HERE)}")
    if not args.no_plot:
        bloquee = next((r for r in rows if r["config"] == "grille" and not r["converged"]), None)
        if bloquee:
            plot_grille(bloquee, f"grille_bloquee_{args.rule}_n{bloquee['n']}_graine{bloquee['seed']}")


def exp_gains(args):
    rows = []
    for q in args.qs:
        rows += run(args.rule, [args.n], args.seeds, args.seed, args.max_rounds, args.mem_len,
                    config=f"q={q}", asym=q, asym_high=args.asym_high)
    nom = f"gains_{args.rule}_n{args.n}"
    path = save_csv(rows, nom)
    print(f"Gains asymétriques : part q qui préfère le rouge (accord préféré = {args.asym_high}), "
          f"règle={args.rule} n={args.n} graines={args.seed}..{args.seed + args.seeds - 1}")
    print(f"  {'q':>4} | {'rouge':>5} | {'bleu':>5} | {'sans consensus':>14} | {'tours moyens':>12} | {'gain moyen':>10}")
    lignes = []
    for q in args.qs:
        sel = [r for r in rows if r["config"] == f"q={q}"]
        res = summarize(sel)
        gain = sum(r["mean_gain"] for r in sel) / len(sel)
        lignes.append((q, res, gain))
        tm = f"{res['tours_moyens']:.1f}" if res["tours_moyens"] is not None else "-"
        print(f"  {q:>4} | {res['rouge_gagne']:>5} | {res['bleu_gagne']:>5} | "
              f"{res['parties'] - res['converge']:>14} | {tm:>12} | {gain:>10.3f}")
    print(f"  CSV : {os.path.relpath(path, HERE)}")
    if not args.no_plot:
        plot_gains(lignes, nom)


def plot_grille(r, nom):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(FIGURES, exist_ok=True)
    side = int(round(r["n"] ** 0.5))
    cells = [[1 if r["colors"][i * side + j] == "R" else 0 for j in range(side)] for i in range(side)]
    fig, ax = plt.subplots(figsize=(4, 4))
    ax.imshow(cells, cmap=matplotlib.colors.ListedColormap(["#2a6fdb", "#d64545"]))
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(nom + "\n" + f"{r['final_red']} rouges après {r['rounds']} tours")
    fig.tight_layout()
    fig.savefig(os.path.join(FIGURES, nom + ".png"), dpi=120)
    plt.close(fig)


def plot_gains(lignes, nom):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(FIGURES, exist_ok=True)
    qs = [q for q, _, _ in lignes]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.6))
    a1.plot(qs, [100 * res["rouge_gagne"] / res["parties"] for _, res, _ in lignes], marker="o", color="#d64545",
            label="rouge gagne")
    a1.plot(qs, [100 * res["bleu_gagne"] / res["parties"] for _, res, _ in lignes], marker="o", color="#2a6fdb",
            label="bleu gagne")
    a1.set_xlabel("q (part qui préfère le rouge)")
    a1.set_ylabel("% des parties")
    a1.legend()
    a2.plot(qs, [g for _, _, g in lignes], marker="o", color="#2e9e5b")
    a2.set_xlabel("q")
    a2.set_ylabel("gain moyen par partie jouée")
    fig.suptitle(nom)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGURES, nom + ".png"), dpi=120)
    plt.close(fig)


def plot_couleur(rows, res, nom):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(FIGURES, exist_ok=True)
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.bar(["rouge", "bleu", "pas de consensus"],
           [res["rouge_gagne"], res["bleu_gagne"], res["parties"] - res["converge"]],
           color=["#d64545", "#2a6fdb", "#999999"])
    ax.set_ylabel("nombre de parties")
    ax.set_title(nom)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGURES, nom + ".png"), dpi=120)
    plt.close(fig)


def plot_taille(rows, nom):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(FIGURES, exist_ok=True)
    data = table_par_n(rows)
    ns = [n for n, _ in data]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.6))
    a1.plot(ns, [res["tours_moyens"] or 0 for _, res in data], marker="o")
    a1.set_xlabel("N (agents)")
    a1.set_ylabel("tours moyens (parties convergées)")
    a2.plot(ns, [100 * res["converge"] / res["parties"] for _, res in data], marker="o", color="#2e9e5b")
    a2.set_xlabel("N (agents)")
    a2.set_ylabel("% de parties convergées")
    a2.set_ylim(0, 105)
    fig.suptitle(nom)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGURES, nom + ".png"), dpi=120)
    plt.close(fig)


def main(argv=None):
    p = argparse.ArgumentParser(description="Expériences du moteur (étape 1)")
    p.add_argument("exp", choices=["couleur", "taille", "voisinage", "gains"])
    p.add_argument("--rule", default="keep", choices=sorted(rules.RULES))
    p.add_argument("--n", type=int, default=100)
    p.add_argument("--ns", type=int, nargs="+", default=[10, 20, 50, 100, 200, 500])
    p.add_argument("--seeds", type=int, default=100)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--max-rounds", type=int, default=2000)
    p.add_argument("--mem-len", type=int, default=None)
    p.add_argument("--qs", type=float, nargs="+", default=[0.5, 0.6, 0.7, 0.8, 0.9])
    p.add_argument("--asym-high", type=float, default=2.0)
    p.add_argument("--no-plot", action="store_true")
    args = p.parse_args(argv)
    {"couleur": exp_couleur, "taille": exp_taille, "voisinage": exp_voisinage, "gains": exp_gains}[args.exp](args)


if __name__ == "__main__":
    main()
