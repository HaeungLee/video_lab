def build_music_prompt(
    mood: str,
    genre: str,
    instruments: list[str],
    structure: str,
    avoid: list[str] | None = None,
) -> str:
    avoid_text = ""
    if avoid:
        avoid_text = " Avoid: " + ", ".join(avoid) + "."
    return (
        f"Create a {mood} {genre} music track. "
        f"Use {', '.join(instruments)}. "
        f"Structure: {structure}."
        f"{avoid_text}"
    )