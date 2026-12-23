import csv
from pathlib import Path

DATA_FILE = Path("records.csv")


def main() -> None:
    records = load_records(DATA_FILE)

    while True:
        print("\n=== Study & Typing Progress Tracker ===")
        print("1. Add a score / WPM record")
        print("2. View all records")
        print("3. View summary & target check")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            name = input("Session name (e.g., TypingClub, Physics): ").strip()
            try:
                score = float(input("Score or WPM: ").strip())
                records = add_record(records, name, score)
                save_records(DATA_FILE, records)
                print(f"Saved: {name} -> {score}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "2":
            if not records:
                print("No records yet. Add one first!")
            else:
                print("\n--- Saved Records ---")
                for i, r in enumerate(records, start=1):
                    print(f"{i}. {r['name']}: {r['score']}")

        elif choice == "3":
            scores = [r["score"] for r in records]
            avg = calculate_average(scores)
            print(f"\nTotal entries: {len(scores)}")
            print(f"Average: {avg:.2f}")
            print(f"Meets 50.0 target? {'YES' if meets_target(avg, 50.0) else 'NO'}")

        elif choice == "4":
            print("Goodbye! Keep up the consistency.")
            break

        else:
            print("Please enter a number from 1 to 4.")


def add_record(records: list[dict], name: str, score: float) -> list[dict]:
    """Validate and append a new score record."""
    if not name or not name.strip():
        raise ValueError("Session name cannot be empty.")
    if score < 0:
        raise ValueError("Score or WPM cannot be negative.")
    updated = list(records)
    updated.append({"name": name.strip(), "score": float(score)})
    return updated


def calculate_average(scores: list[float]) -> float:
    """Return the average of a list of numbers, or 0.0 if empty."""
    if not scores:
        return 0.0
    return sum(scores) / len(scores)


def meets_target(value: float, target: float = 50.0) -> bool:
    """Check whether a score/average meets or exceeds the target."""
    return value >= target


def load_records(path: Path) -> list[dict]:
    """Load saved records from CSV if the file exists."""
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return [
            {"name": row["name"], "score": float(row["score"])}
            for row in csv.DictReader(f)
        ]


def save_records(path: Path, records: list[dict]) -> None:
    """Write all records to CSV."""
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "score"])
        writer.writeheader()
        writer.writerows(records)


if __name__ == "__main__":
    main()