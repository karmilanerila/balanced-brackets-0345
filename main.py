import sys

CLOSE = {40: 41, 91: 93, 123: 125}

def balanced(line):
    stack = []
    for b in line:
        if b in CLOSE:
            stack.append(CLOSE[b])
        elif b in (41, 93, 125):
            if not stack or stack.pop() != b:
                return False
    return not stack

def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    out = []
    for line in lines:
        out.append(b"true" if balanced(line) else b"false")
    if out:
        sys.stdout.buffer.write(b"\n".join(out) + b"\n")

if __name__ == "__main__":
    main()
