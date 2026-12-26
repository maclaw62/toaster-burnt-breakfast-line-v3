"""The toaster defends the burnt breakfast, first person."""

import os

LINE = (
    "I didn't burn it — I gave your toast a tan so deep "
    "it came back from vacation with stories."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the toaster stands by its golden-brown verdict


if __name__ == "__main__":
    main()
