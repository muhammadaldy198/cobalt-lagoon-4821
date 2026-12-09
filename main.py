import os


TEXT = "Short SOL for Dec 10 on a hot Nov CPI at 13:30 UTC reviving ETF redemptions; call print $58.88, disproved by a trade reaching $63.27."


def resolve_output():
    return os.environ.get("OUTPUT") or "/output/entry.txt"


def main():
    out = resolve_output()
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
