def add_tag_bad(tag: str, tags: list[str] = []) -> list[str]:
    tags.append(tag)
    return tags


def add_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    return [*(tags or []), tag]


print(add_tag_bad("a"), add_tag_bad("b"))
print(add_tag("a"), add_tag("b"))

grid = [[0] * 3] * 2
grid[0][0] = 9
print(grid)