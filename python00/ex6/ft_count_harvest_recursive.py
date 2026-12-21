def ft_count_harvest_recursive() -> None:
    print("Days until harvest:")
    days = int(input())
    count = 1
    recursion(days, count)


def recursion(days, count) -> None:
    if count <= days:
        print(f"Day {count}")
        recursion(days, count += 1)
    else:
        print("Harvest time!")


ft_count_harvest_recursive()
