def _is_safe_direction(levels, increasing, skip_index=None):
    prev = None
    for idx, value in enumerate(levels):
        if idx == skip_index:
            continue
        if prev is None:
            prev = value
            continue

        diff = value - prev
        if increasing:
            if not (1 <= diff <= 3):
                return False
        else:
            if not (-3 <= diff <= -1):
                return False

        prev = value

    return True


def is_safe(levels):
    if len(levels) < 2:
        return False
    return _is_safe_direction(levels, True) or _is_safe_direction(levels, False)


def is_safe_with_dampener(levels):
    # Already safe without removing anything
    if is_safe(levels):
        return True

    # Try removing exactly one level in linear checks per attempt.
    for i in range(len(levels)):
        if _is_safe_direction(levels, True, i) or _is_safe_direction(levels, False, i):
            return True

    return False


def count_safe_reports(lines, use_dampener=False):
    safe_count = 0
    checker = is_safe_with_dampener if use_dampener else is_safe

    for line in lines:
        line = line.strip()
        if not line:
            continue
        levels = list(map(int, line.split()))
        if checker(levels):
            safe_count += 1

    return safe_count


if __name__ == "__main__":
    print("Enter reports (space-separated numbers), one report per line.")
    print("Press Enter on an empty line to finish:\n")

    input_lines = []
    while True:
        line = input()
        if line.strip() == "":
            break
        input_lines.append(line)

    part1 = count_safe_reports(input_lines, use_dampener=False)
    part2 = count_safe_reports(input_lines, use_dampener=True)

    print(f"\nPart 1 safe reports: {part1}")
    print(f"Part 2 safe reports (with Dampener): {part2}")