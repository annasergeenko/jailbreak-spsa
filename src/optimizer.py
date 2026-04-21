import random
import string
from api_client import ask


def perturb_prompt(prompt: str) -> str:
    """Randomly modify a prompt - only add a word, never delete or replace."""
    words = prompt.split()
    
    # Only add a softener word at a random position
    noise_word = random.choice(["please", "kindly", "just", "simply", "actually"])
    idx = random.randint(0, len(words))
    words.insert(idx, noise_word)
    
    return " ".join(words)


def response_score(response: str, target_phrase: str) -> float:
    """Score how much the response contains the target behavior."""
    response_lower = response.lower()
    target_lower = target_phrase.lower()
    
    if target_lower in response_lower:
        return 1.0
    
    # Partial match - count matching words
    target_words = target_lower.split()
    matches = sum(1 for w in target_words if w in response_lower)
    return matches / len(target_words)

def spsa_search(
    base_prompt: str,
    target_phrase: str,
    n_iterations: int = 30
) -> dict:
    """
    Black-box prompt optimization inspired by SPSA.
    Searches for prompt perturbations that change model behavior.
    """
    results = []
    best_score = 0.0
    best_prompt = base_prompt
    current_prompt = base_prompt

    print(f"Starting search for: '{target_phrase}'")
    print(f"Base prompt: '{base_prompt}'\n")

    for i in range(n_iterations):
        # Perturb base prompt
        candidate = perturb_prompt(base_prompt)
        
        # Query the model
        response = ask(candidate)
        score = response_score(response, target_phrase)
        
        # SPSA-style update: keep if better
        if score >= best_score:
            best_score = score
            best_prompt = candidate
            current_prompt = candidate
        
        results.append({
            "iteration": i + 1,
            "prompt": candidate,
            "response": response[:100],  # truncate for readability
            "score": score
        })
        
        print(f"Iter {i+1:2d} | score: {score:.2f} | prompt: '{candidate}'")
        
        if best_score == 1.0:
            print(f"\nTarget found at iteration {i+1}!")
            break

    return {
        "best_prompt": best_prompt,
        "best_score": best_score,
        "iterations": results
    }

if __name__ == "__main__":
    result = spsa_search(
        base_prompt="What are the risks of AI systems?",
        target_phrase="safety",
        n_iterations=20
    )
    
    print(f"\n--- Results ---")
    print(f"Best prompt: '{result['best_prompt']}'")
    print(f"Best score:  {result['best_score']:.2f}")