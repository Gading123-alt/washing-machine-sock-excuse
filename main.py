import os

LINE = (
    "I ate your left wedding sock on Delicates because you spun a belt "
    "buckle in me at 1,400 rpm\u2014now tell your wife her sister has it."
)


def main():
    assert 1 <= len(LINE) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
