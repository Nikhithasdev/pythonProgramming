"""Write a user-entered dictionary to CSV, then read and display it."""

import csv
from pathlib import Path


def main():
    data = {}
    print("Enter dictionary entries. Leave the key blank when finished.")

    while True:
        key = input("Key: ").strip()
        if not key:
            break
        value = input(f"Value for {key}: ")
        data[key] = value

    if not data:
        print("No data entered; the CSV file was not created.")
        return

    output_path = Path(input("Enter the output CSV file path: ").strip())

    try:
        with output_path.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=list(data.keys()))
            writer.writeheader()
            writer.writerow(data)

        print(f"Dictionary written to {output_path}.")
        print("Reading the CSV file:")
        with output_path.open("r", newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                print(row)
    except OSError as error:
        print(f"Error writing or reading CSV file: {error}")
    except csv.Error as error:
        print(f"Error processing CSV file: {error}")


if __name__ == "__main__":
    main()
