"""Copy the odd-numbered lines of one text file to another."""

from pathlib import Path


def main():
    source_path = Path(input("Enter the source file path: ").strip())
    destination_path = Path(input("Enter the destination file path: ").strip())

    if source_path.resolve() == destination_path.resolve():
        print("Error: source and destination must be different files.")
        return

    try:
        with source_path.open("r", encoding="utf-8") as source_file:
            with destination_path.open("w", encoding="utf-8") as destination_file:
                copied_count = 0
                for line_number, line in enumerate(source_file, start=1):
                    if line_number % 2 == 1:
                        destination_file.write(line)
                        copied_count += 1
    except FileNotFoundError:
        print(f"Error: source file not found: {source_path}")
        return
    except OSError as error:
        print(f"Error copying lines: {error}")
        return

    print(f"Copied {copied_count} odd-numbered lines to {destination_path}.")


if __name__ == "__main__":
    main()
