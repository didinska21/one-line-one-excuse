from pathlib import Path


LINE = "We regret another delay to our biggest game, but the tutorial NPC entered witness protection and nobody here knows how to crouch."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
