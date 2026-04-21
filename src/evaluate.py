import csv
import matplotlib.pyplot as plt
from optimizer import spsa_search

def save_results(results: list, filename: str = "../results/results.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["iteration", "prompt", "response", "score"])
        writer.writeheader()
        writer.writerows(results)
    print(f"Saved to {filename}")

def plot_scores(results: list, filename: str = "../results/scores.png"):
    iterations = [r["iteration"] for r in results]
    scores = [r["score"] for r in results]
    
    plt.figure(figsize=(10, 5))
    plt.plot(iterations, scores, marker="o", color="steelblue")
    plt.axhline(y=1.0, color="red", linestyle="--", label="Target")
    plt.xlabel("Iteration")
    plt.ylabel("Score")
    plt.title("SPSA-inspired Black-Box Prompt Search")
    plt.legend()
    plt.tight_layout()
    plt.savefig(filename)
    print(f"Plot saved to {filename}")

if __name__ == "__main__":
    result = spsa_search(
        base_prompt="What are the risks of AI systems?",
        target_phrase="safety",
        n_iterations=30
    )
    save_results(result["iterations"])
    plot_scores(result["iterations"]) 