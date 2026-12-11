"""Write one dog's-eye Yelp review of its owner to /output/entry.txt."""

import os

REVIEW = (
    "★★★★☆ He said 'car ride' and drove me to the vet; he said 'spa day' "
    "and meant bath. Honesty: zero stars. But he held my paw through my "
    "shots and whispered 'almost done,' so I've renewed for life."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    print(REVIEW)
    print(f"({len(REVIEW)} characters)")


if __name__ == "__main__":
    main()
