with open("Idk.txt", "w") as file:
    file.write("Python is a powerful programming language.\n")
    file.write("File handling allows data persistence across sessions.\n")
    file.write("Mastering file operations improves code efficiency.\n")

print("=== ORIGINAL FILE CONTENT ===")
with open("Idk.txt", "r") as file:
    print(file.read())

num_lines = 0
num_words = 0
num_chars = 0

with open("Idk.txt", "r") as file:
    for line in file:
        num_lines += 1
        num_chars += len(line)
        words = line.split()
        num_words += len(words)

print("=== FILE METRICS & ANALYSIS ===")
print(f"Total Lines      : {num_lines}")
print(f"Total Words      : {num_words}")
print(f"Total Characters : {num_chars}")

with open("Idk.txt", "r") as file:
    print("\n=== CURSOR TRACKING (TELL & SEEK) ===")
    print("Initial cursor position:", file.tell())
    first_chunk = file.read(15)
    print("Read first 15 chars    :", repr(first_chunk))
    print("New cursor position     :", file.tell())
    
    file.seek(0)
    print("Cursor after seek(0)    :", file.tell())
    reset_chunk = file.read(6)
    print("Read after reset        :", repr(reset_chunk))

summary_file = "file_summary.txt"
with open(summary_file, "w") as file:
    file.write("FILE ANALYSIS SUMMARY\n")
    file.write("=====================\n")
    file.write(f"Lines: {num_lines}\n")
    file.write(f"Words: {num_words}\n")
    file.write(f"Characters: {num_chars}\n")

print(f"\nSummary report generated in '{summary_file}'.")