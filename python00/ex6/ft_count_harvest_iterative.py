def ft_count_harvest_iterative() -> None:
    print("Days until harvest:")
    days = int(input())
    count = range(days)
    for n in count:
        print(f"Day {n+1}")
    print("Harvest time!")


ft_count_harvest_iterative()
