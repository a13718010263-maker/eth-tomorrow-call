import os

LINE = "ETH falls to $1,380 tomorrow as Bitcoin breaks below $48,000, extending a -19% weekly slide. Wrong if ETH closes above $1,500."


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 240 and line.strip(), "line must be 1-240 chars"
    assert "\n" not in line, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
