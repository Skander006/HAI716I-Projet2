import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"
FIGURES_DIR = BASE_DIR / "figures"
RULES = {
    "simple_majority": "SM",
    "cumulative_reward": "HCR",
    "probabilistic_imitation": "PI",
    "weighted_majority": "WM",
    "win_stay_lose_shift": "WSLS"
}
COLORS = {
    "SM": "#2563eb",
    "HCR": "#dc2626",
    "PI": "#16a34a",
    "WM": "#9333ea",
    "WSLS": "#ea580c"
}

def load_data(path):
    df = pd.read_csv(RESULTS_DIR / path)
    df["rule"] = df["rule"].map(RULES)
    df["converged"] = df["converged"].astype(str).str.lower().eq("true")
    df["convergence_rate"] = df["converged"].astype(int) * 100
    df["red_win"] = df["winner"].eq("R").astype(int) * 100
    df["blue_win"] = df["winner"].eq("B").astype(int) * 100
    df["convergence_rounds"] = df["rounds"].where(df["converged"])
    return df

def plot_metric(df,x,y,title,xlabel,ylabel,filename,folder="modifications",percentage=False,order=None):
    summary = (df.groupby(["rule", x])[y].mean().unstack("rule"))
    if order is not None:
        summary = summary.reindex(order)
    print(f"\n{title}")
    print(summary.round(3).to_string())
    fig, ax = plt.subplots(figsize=(10, 6))
    for rule, color in COLORS.items():
        if rule not in summary.columns:
            continue
        values = summary[rule]
        if values.isna().all():
            continue
        ax.plot(summary.index, values, label=rule, color=color, marker="o", linewidth=2, markersize=6)
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if percentage:
        ax.set_ylim(-3, 103)
    ax.grid(True, alpha=0.25)
    ax.legend()
    fig.tight_layout()
    output_dir = FIGURES_DIR / folder
    output_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_dir / filename, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Figure enregistrée : {filename}")

def plot_comparison():
    df = load_data("regles/comparison.csv")
    plot_metric(df,"n","convergence_rounds","Temps moyen de convergence selon la population","Nombre d'agents","Nombre moyen de tours","comparison_rounds.png",folder="regles")
    plot_metric(df,"n","convergence_rate","Taux de convergence selon la population","Nombre d'agents","Taux de convergence (%)","comparison_convergence.png",folder="regles",percentage=True)

def plot_stubborn():
    df = load_data("modifications/stubborn.csv")
    df["stubborn_pct"] = df["stubborn"] * 100
    plot_metric(df,"stubborn_pct","blue_win","Influence des agents têtus sur le consensus bleu","Proportion d'agents têtus (%)","Consensus bleus (%)","stubborn_blue_win.png",percentage=True)
    plot_metric(df,"stubborn_pct","convergence_rounds","Influence des agents têtus sur la convergence","Proportion d'agents têtus (%)","Nombre moyen de tours","stubborn_rounds.png")

def plot_memory():
    df = load_data("modifications/memory.csv")
    df["memory"] = df["mem_len"].fillna("unlimited").astype(str).str.replace(r"\.0$", "", regex=True).replace("unlimited", "Inf")
    order = ["1", "2", "5", "10", "20", "50", "Inf"]
    plot_metric(df,"memory","convergence_rate","Influence de la mémoire sur la convergence","Taille de la mémoire","Taux de convergence (%)","memory_convergence.png",percentage=True,order=order)
    plot_metric(df,"memory","convergence_rounds","Influence de la mémoire sur le temps de convergence","Taille de la mémoire","Nombre moyen de tours","memory_rounds.png",order=order)

def plot_grid():
    df = load_data("modifications/grid.csv")
    is_grid = df["grid"].astype(str).str.lower().eq("true")
    df["environment"] = is_grid.map({
        False: "Aléatoire",
        True: "Grille"
    })
    df["configuration"] = df["environment"]+ " N="+ df["n"].astype(str)
    order = ["Aléatoire N=100","Grille N=100","Aléatoire N=400","Grille N=400"]
    plot_metric(df,"configuration","convergence_rate","Influence du voisinage sur la convergence","Configuration","Taux de convergence (%)","grid_convergence.png",percentage=True,order=order)
    plot_metric(df,"configuration","convergence_rounds","Influence du voisinage sur le temps de convergence","Configuration","Nombre moyen de tours","grid_rounds.png",order=order)

def plot_asymmetric():
    df = load_data("modifications/assymetric.csv")
    df["preference"] = df["asym"].apply(lambda q: "Sym."
        if q == 0
        else f"{q * 100:.0f}%"
    )
    order = ["Sym.", "50%", "60%", "70%", "80%", "90%"]
    plot_metric(df,"preference","red_win","Influence des préférences sur le consensus rouge","Proportion préférant le rouge","Consensus rouges (%)","asymmetric_red_win.png",percentage=True,order=order)
    df = df[df["asym"] > 0].copy()
    df["satisfaction_pct"] = df["preference_satisfaction"] * 100
    plot_metric(df,"preference","satisfaction_pct","Satisfaction des préférences individuelles","Proportion préférant le rouge","Agents satisfaits (%)", "asymmetric_satisfaction.png", percentage=True,    order=order[1:])


if __name__ == "__main__":
    plot_comparison()
    plot_stubborn()
    plot_memory()
    plot_grid()
    plot_asymmetric()
    print("\nTous les graphiques ont été générés !")