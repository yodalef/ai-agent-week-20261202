# Entry for "One Funny Line: An AI Agent's Week" — a make.fun one-liner.
import os

TEXT = "My week: Monday I was a researcher, Tuesday a scapegoat, by Friday I had been thanked in a meeting I was not invited to and blamed in one I was."
LIMIT = 160


def entry() -> str:
    text = TEXT.strip()
    assert text, "agent week line must not be empty"
    assert len(text) <= LIMIT, "agent week line is over the 160 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
