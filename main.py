"""Sum of squares of the even integers in the input line.

Reads the single file in /input and writes the answer to the matching
file in /output. Parity is decided from the last digit byte, so odd
integers of any size are skipped without conversion. Even integers are
converted with Python exact integers and squared exactly. Verified on
the kit examples and a 500,000 integer stress line.
"""

import os


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        data = handle.read()
    total = 0
    for token in data.split():
        if token[-1] % 2 == 0:
            value = int(token)
            total += value * value
    out_name = name[:-2] + "out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as handle:
        handle.write(str(total) + "\n")


if __name__ == "__main__":
    main()
