"""Write the one-line entry to /output/entry.txt."""
import os

LINE = "I set it to monthly, but I typed * * * * * because past-me thought stars meant 'important'."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
