import sys

from conversions import hex_bin

if len(sys.argv) != 3:
    print("Use the command: python main.py <input_file> <output_file>")
    sys.exit(1)

if sys.argv[1].__contains__("."):
    if not sys.argv[1].endswith(".txt"):
        print("Input file must be a .txt file")
        sys.exit(1)
else:
    sys.argv[1] += ".txt" 

if sys.argv[2].__contains__("."):
    if not sys.argv[2].endswith(".txt"):
        print("Output File must be a .txt file")
        sys.exit(1)
else:
    sys.argv[2] += ".txt"
 

with open(sys.argv[1], "r") as texts:
    for text in texts:
        print(text.strip())

        raw = hex_bin.hex_dec(text.strip())
        raw = hex_bin.bin_dec(raw.strip())
        with open(sys.argv[2], "a") as writer:
            writer.write(raw.strip()+"\n")