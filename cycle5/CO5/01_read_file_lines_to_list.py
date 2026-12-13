"""Read a text file line by line and store the lines in a list."""

from pathlib import Path


def main():
    file_path = input("Enter the path to the text file: ").strip()

    try:
        with Path(file_path).open("r", encoding="utf-8") as file:
            lines = [line.rstrip() for line in file]
    except FileNotFoundError:
        print(f"Error: file not found: {file_path}")
        return
    except OSError as error:
        print(f"Error reading file: {error}")
        return

    print("Lines stored in the list:")
    print(lines)


if __name__ == "__main__":
    main()
