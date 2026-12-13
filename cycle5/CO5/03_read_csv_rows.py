"""Read a CSV file row by row and print each row as a list of strings."""

import csv
from pathlib import Path


def main():
    file_path = input("Enter the path to the CSV file: ").strip()

    try:
        with Path(file_path).open("r", newline="", encoding="utf-8") as csv_file:
            reader = csv.reader(csv_file)
            print("CSV rows:")
            for row in reader:
                print(row)
    except FileNotFoundError:
        print(f"Error: CSV file not found: {file_path}")
    except OSError as error:
        print(f"Error reading CSV file: {error}")
    except csv.Error as error:
        print(f"Error parsing CSV file: {error}")


if __name__ == "__main__":
    main()
