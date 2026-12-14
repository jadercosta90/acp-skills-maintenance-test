import json
import sys


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit("uso: count.py <entrada> <saida.json>")
    with open(sys.argv[1], encoding="utf-8") as source:
        text = source.read()
    result = {"words": len(text.split()), "lines": len(text.splitlines()), "characters": len(text)}
    with open(sys.argv[2], "w", encoding="utf-8") as target:
        json.dump(result, target, ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
