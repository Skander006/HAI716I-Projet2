import csv
import time
from pathlib import Path
from engine import simulate
from rules import RULES

RULE_NAMES = ["simple_majority","cumulative_reward","probabilistic_imitation","weighted_majority","win_stay_lose_shift"]
POPULATIONS = [10, 50, 100, 200, 500]
SEEDS = range(100)
MAX_ROUNDS = 2000
MEM_LEN = 10
OUTPUT_DIR = Path(__file__).resolve().parent / "results" / "regles"
OUTPUT_DIR_MODIF = Path(__file__).resolve().parent / "results" / "modifications"
OUTPUT_FILE = OUTPUT_DIR / "comparison.csv"

def run_comparison():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    fields = ["rule","n","seed","mem_len","converged","rounds","winner","init_red","final_red","mean_gain"]
    total = len(RULE_NAMES) * len(POPULATIONS) * len(SEEDS)
    completed = 0
    start_time = time.time()
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for rule_name in RULE_NAMES:
            print(f"\nRègle : {rule_name}")
            for n in POPULATIONS:
                for seed in SEEDS:
                    result = simulate(rule=RULES[rule_name],n=n,seed=seed,max_rounds=MAX_ROUNDS,mem_len=MEM_LEN)
                    writer.writerow({
                        "rule": rule_name,
                        "n": n,
                        "seed": seed,
                        "mem_len": MEM_LEN,
                        "converged": result["converged"],
                        "rounds": result["rounds"],
                        "winner": result["winner"],
                        "init_red": result["init_red"],
                        "final_red": result["final_red"],
                        "mean_gain": result["mean_gain"]
                    })
                    file.flush()
                    completed += 1
                    if completed % 10 == 0:
                        progress = completed / total * 100
                        print(f"Progression : {completed}/{total} " f"({progress:.2f} %)")
                print(f"Population {n} : terminée")
    elapsed = time.time() - start_time
    print("\nExpérimentations terminées !")
    print(f"Nombre de simulations : {completed}")
    print(f"Durée totale : {elapsed:.2f} secondes")
    print(f"Résultats enregistrés dans : {OUTPUT_FILE}")

def run_stubborn_experiment():
    OUTPUT_DIR_MODIF.mkdir(parents=True, exist_ok=True)
    output_file = OUTPUT_DIR_MODIF / "stubborn.csv"
    n = 100
    proportions = [0, 0.01, 0.02, 0.05, 0.10, 0.15, 0.20]
    fields = ["rule", "n", "seed", "stubborn", "mem_len", "converged", "rounds", "winner", "init_red", "final_red", "final_blue_ratio", "mean_gain"]
    total = len(RULE_NAMES) * len(proportions) * len(SEEDS)
    completed = 0
    start_time = time.time()
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for rule_name in RULE_NAMES:
            print(f"\nRègle : {rule_name}")
            for proportion in proportions:
                for seed in SEEDS:
                    result = simulate(rule=RULES[rule_name], n=n, seed=seed, max_rounds=MAX_ROUNDS, mem_len=MEM_LEN, stubborn=proportion, stubborn_color="B")
                    writer.writerow({
                        "rule": rule_name,
                        "n": n,
                        "seed": seed,
                        "stubborn": proportion,
                        "mem_len": MEM_LEN,
                        "converged": result["converged"],
                        "rounds": result["rounds"],
                        "winner": result["winner"],
                        "init_red": result["init_red"],
                        "final_red": result["final_red"],
                        "final_blue_ratio": (n - result["final_red"]) / n,
                        "mean_gain": result["mean_gain"]
                    })
                    file.flush()
                    completed += 1
                    if completed % 10 == 0:
                        progress = completed / total * 100
                        print(f"Progression : {completed}/{total}" f" ({progress:.2f} %)")
                print(f"Agents têtus : {proportion * 100:.0f}% : terminé")
    elapsed = time.time() - start_time
    print("\nExpérimentations terminées !")
    print(f"Nombre de simulations : {completed}")
    print(f"Durée totale : {elapsed:.2f} secondes")
    print(f"Résultats enregistrés dans : {output_file}")

def run_memory_experiment():
    OUTPUT_DIR_MODIF.mkdir(parents=True, exist_ok=True)
    output_file = OUTPUT_DIR_MODIF / "memory.csv"
    n = 100
    memory_sizes = [1, 2, 5, 10, 20, 50, None]
    fields = ["rule", "n", "seed", "mem_len","converged", "rounds", "winner", "init_red", "final_red", "mean_gain"]
    total = len(RULE_NAMES) * len(memory_sizes) * len(SEEDS)
    completed = 0
    start_time = time.time()
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for rule_name in RULE_NAMES:
            print(f"\nRègle : {rule_name}")
            for mem_len in memory_sizes:
                for seed in SEEDS:
                    result = simulate(rule=RULES[rule_name],n=n,seed=seed,max_rounds=MAX_ROUNDS,mem_len=mem_len)
                    writer.writerow({
                        "rule": rule_name,
                        "n": n,
                        "seed": seed,
                        "mem_len": mem_len if mem_len is not None else "unlimited",
                        "converged": result["converged"],
                        "rounds": result["rounds"],
                        "winner": result["winner"],
                        "init_red": result["init_red"],
                        "final_red": result["final_red"],
                        "mean_gain": result["mean_gain"]
                    })
                    file.flush()
                    completed += 1
                    if completed % 10 == 0:
                        progress = completed / total * 100
                        print(f"Progression : {completed}/{total}" f" ({progress:.2f} %)")
                print(f"Mémoire {mem_len} : terminée")
    elapsed = time.time() - start_time
    print("\nExpérimentations terminées !")
    print(f"Nombre de simulations : {completed}")
    print(f"Durée totale : {elapsed:.2f} secondes")
    print(f"Résultats enregistrés dans : {output_file}")

def run_grid_experiment():
    OUTPUT_DIR_MODIF.mkdir(parents=True, exist_ok=True)
    output_file = OUTPUT_DIR_MODIF / "grid.csv"
    populations = [100, 400]
    environments = [False, True]
    fields = ["rule","n","seed","grid","mem_len","converged","rounds","winner","init_red","final_red","mean_gain"]
    total = len(RULE_NAMES)* len(populations)* len(environments)* len(SEEDS)
    completed = 0
    start_time = time.time()
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for rule_name in RULE_NAMES:
            print(f"\nRègle : {rule_name}")
            for n in populations:
                for grid in environments:
                    environment = ("Voisinage" if grid else "Aléatoire")
                    for seed in SEEDS:
                        result = simulate(rule=RULES[rule_name], n=n, seed=seed, max_rounds=MAX_ROUNDS, mem_len=MEM_LEN, grid=grid)
                        writer.writerow({
                            "rule": rule_name,
                            "n": n,
                            "seed": seed,
                            "grid": grid,
                            "mem_len": MEM_LEN,
                            "converged": result["converged"],
                            "rounds": result["rounds"],
                            "winner": result["winner"],
                            "init_red": result["init_red"],
                            "final_red": result["final_red"],
                            "mean_gain": result["mean_gain"]
                        })
                        file.flush()
                        completed += 1
                        if completed % 10 == 0:
                            progress = completed / total * 100
                            print(f"Progression : " f"{completed}/{total} " f"({progress:.2f} %)")
                    print(f"Population {n} - " f"{environment} : terminé")
    elapsed = time.time() - start_time
    print("\nExpérimentations terminées !")
    print(f"Nombre de simulations : {completed}")
    print(f"Durée totale : {elapsed:.2f} secondes")
    print(f"Résultats enregistrés dans : {output_file}")


def run_asymmetric_experiment():
    OUTPUT_DIR_MODIF.mkdir(parents=True, exist_ok=True)
    output_file = OUTPUT_DIR_MODIF / "assymetric.csv"
    n = 100
    proportions = [0.0, 0.5, 0.6, 0.7, 0.8, 0.9]
    fields = ["rule", "n", "seed", "asym", "asym_high", "mem_len", "converged", "rounds", "winner", "init_red", "final_red", "mean_gain", "preference_satisfaction"]
    total = len(RULE_NAMES)* len(proportions)* len(SEEDS)
    completed = 0
    start_time = time.time()
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for rule_name in RULE_NAMES:
            print(f"\nRègle : {rule_name}")
            for proportion in proportions:
                for seed in SEEDS:
                    result = simulate(rule=RULES[rule_name], n=n, seed=seed, max_rounds=MAX_ROUNDS, mem_len=MEM_LEN, asym=proportion, asym_high=2.0)
                    writer.writerow({
                        "rule": rule_name,
                        "n": n,
                        "seed": seed,
                        "asym": proportion,
                        "asym_high": 2.0,
                        "mem_len": MEM_LEN,
                        "converged": result["converged"],
                        "rounds": result["rounds"],
                        "winner": result["winner"],
                        "init_red": result["init_red"],
                        "final_red": result["final_red"],
                        "mean_gain": result["mean_gain"],
                        "preference_satisfaction":
                            result["preference_satisfaction"]
                    })
                    file.flush()
                    completed += 1
                    if completed % 10 == 0:
                        progress = completed / total * 100
                        print(f"Progression : " f"{completed}/{total} " f"({progress:.2f} %)")
                print(f"Proportion {proportion} : terminée")
    elapsed = time.time() - start_time
    print("\nExpérimentations terminées !")
    print(f"Nombre de simulations : {completed}")
    print(f"Durée totale : {elapsed:.2f} secondes")
    print(f"Résultats enregistrés dans : {output_file}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--experiment", choices=["comparison", "stubborn", "memory", "grid", "assymetric"], default="comparison")
    args = parser.parse_args()

    if args.experiment == "comparison":
        run_comparison()
    elif args.experiment == "stubborn":
        run_stubborn_experiment()
    elif args.experiment == "memory":
        run_memory_experiment()
    elif args.experiment == "grid":
        run_grid_experiment()
    elif args.experiment == "assymetric":
        run_asymmetric_experiment()