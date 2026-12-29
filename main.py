import os
import sys

# Only these six bytes count; every other byte is ignored.
BRACKETS = b"()[]{}"
DELETE = bytes(b for b in range(256) if b not in BRACKETS)
CLOSE_FOR = {40: 41, 91: 93, 123: 125}


def balanced(line):
    stack = []
    for b in line.translate(None, DELETE):
        closer = CLOSE_FOR.get(b)
        if closer is not None:
            stack.append(closer)
        elif not stack or stack.pop() != b:
            return False
    return not stack


def solve(data):
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        lines.pop()
    out = [b"true" if balanced(line) else b"false" for line in lines]
    return b"\n".join(out) + b"\n"


def main():
    input_dir = os.environ.get("BRACKETS_INPUT_DIR", "/input")
    output_dir = os.environ.get("BRACKETS_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(input_dir):
        names = sorted(os.listdir(input_dir))
    if names:
        name = names[0]
        with open(os.path.join(input_dir, name), "rb") as f:
            data = f.read()
        stem = name[:-3] if name.endswith(".in") else name
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, stem + ".out"), "wb") as f:
            f.write(solve(data))
    elif len(sys.argv) > 1:
        with open(sys.argv[1], "rb") as f:
            sys.stdout.buffer.write(solve(f.read()))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
