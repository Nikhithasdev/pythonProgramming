"""Read selected columns from a CSV file and print their contents."""

import csv
from pathlib import Path


def main():
    file_path = input("Enter the path to the CSV file: ").strip()
    requested_columns = [
        column.strip()
        for column in input("Enter column names, separated by commas: ").split(",")
        if column.strip()
    ]

    if not requested_columns:
        print("Error: enter at least one column name.")
        return

    try:
        with Path(file_path).open("r", newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            if not reader.fieldnames:
                print("Error: the CSV file must have a header row.")
                return

            missing_columns = [
                column for column in requested_columns
                if column not in reader.fieldnames
            ]
            if missing_columns:
                print("Error: column(s) not found: " + ", ".join(missing_columns))
                print("Available columns: " + ", ".join(reader.fieldnames))
                return

            print(" | ".join(requested_columns))
            for row in reader:
                print(" | ".join(row.get(column, "") or "" for column in requested_columns))
    except FileNotFoundError:
        print(f"Error: CSV file not found: {file_path}")
    except OSError as error:
        print(f"Error reading CSV file: {error}")
    except csv.Error as error:
        print(f"Error parsing CSV file: {error}")


if __name__ == "__main__":
    main()
