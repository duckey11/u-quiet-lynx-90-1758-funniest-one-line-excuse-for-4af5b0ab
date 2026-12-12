import os

LINE = "I taught Grandma Rose FaceTime at 8:04; by 8:17 she'd added my boss, screen-shared my bath-time baby photos with him, and he'd texted, 'Take today off, champ.'"


def main():
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        os.chmod(output_dir, 0o755)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
