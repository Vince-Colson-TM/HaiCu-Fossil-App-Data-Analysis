#!/usr/bin/env python3
import argparse
import csv
from pathlib import Path


COLUMNS_TO_REMOVE = {
    "id",
    "created_at",
    "app_language",
    "user_id",
    "chat_quick_option_count",
    "task1_interaction_count",
    "contact_email",
}


def move_field_after(fields: list[str], field_to_move: str, after_field: str) -> list[str]:
    if field_to_move not in fields or after_field not in fields:
        return fields

    reordered = [field for field in fields if field != field_to_move]
    insert_at = reordered.index(after_field) + 1
    reordered.insert(insert_at, field_to_move)
    return reordered


def clean_csv(input_path: Path, output_path: Path) -> None:
    with input_path.open("r", newline="", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)

        if reader.fieldnames is None:
            raise ValueError("Input CSV has no header row.")

        output_fields = [
            field for field in reader.fieldnames if field not in COLUMNS_TO_REMOVE
        ]
        output_fields = move_field_after(output_fields, "task1_q6", "task1_q5")
        output_fields = move_field_after(output_fields, "task2_q6", "task2_q5")

        with output_path.open("w", newline="", encoding="utf-8") as outfile:
            writer = csv.DictWriter(outfile, fieldnames=output_fields)
            writer.writeheader()

            for row in reader:
                cleaned_row = {
                    key: value for key, value in row.items() if key in output_fields
                }
                writer.writerow(cleaned_row)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create a cleaned CSV with selected columns removed."
    )
    parser.add_argument(
        "input_csv",
        nargs="?",
        default="research_sessions_data.csv",
        help="Path to input CSV file (default: research_sessions_data.csv)",
    )
    parser.add_argument(
        "output_csv",
        nargs="?",
        default="research_sessions_data_cleaned.csv",
        help="Path to output CSV file (default: research_sessions_data_cleaned.csv)",
    )

    args = parser.parse_args()
    clean_csv(Path(args.input_csv), Path(args.output_csv))
    print(f"Cleaned CSV written to: {args.output_csv}")


if __name__ == "__main__":
    main()