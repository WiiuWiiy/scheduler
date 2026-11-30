import re
from loader import getdir

re_section = re.compile(r"^##\s*(.*)$")
re_start = re.compile(r"^##\s+Надо\b")
re_item = re.compile(r"^-\s*\[[ xX]\]\s*(.*)$")


def readfrom() -> list[str]:
    result: list[str] = []
    read = False
    current: str | None = None

    def flush():
        nonlocal current
        if current is not None:
            result.append(current)
            current = None

    with open(getdir(), "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue

            if re_start.match(line):
                flush()
                read = True
                continue

            if re_section.match(line):
                flush()
                read = False
                continue

            if not read:
                continue

            m = re_item.match(line)
            if m:
                flush()
                current = m.group(1)
                continue

            if current is not None:
                current += " " + line
            else:
                current = line

    flush()
    return result


def tofile() -> None:
    items: list[str] = readfrom()
    with open("out.txt", "w", encoding="utf-8") as f:
        f.writelines(line + "\n" for line in items)
