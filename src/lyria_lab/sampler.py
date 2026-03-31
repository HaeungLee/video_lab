def score_prompt(prompt: str) -> int:
    score = 0
    if len(prompt) < 280:
        score += 2
    if "Structure:" in prompt:
        score += 2
    if "Avoid:" in prompt:
        score += 1
    keywords = ["cinematic", "ambient", "drums", "piano", "synth", "vocal"]
    score += sum(1 for k in keywords if k in prompt.lower())
    return score