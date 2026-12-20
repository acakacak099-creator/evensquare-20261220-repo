import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(in_dir))
    src = os.path.join(in_dir, names[0])
    with open(src, "rb") as f:
        data = f.read()
    total = 0
    even_last = b"02468"
    for tok in data.split():
        # Parity lives in the last digit; skip odd tokens without
        # paying to parse a possibly thousand-digit integer.
        if tok[-1] in even_last:
            n = int(tok)
            total += n * n
    stem = names[0][:-3] if names[0].endswith(".in") else names[0]
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, stem + ".out")
    with open(dst, "w") as f:
        f.write(str(total) + "\n")
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
