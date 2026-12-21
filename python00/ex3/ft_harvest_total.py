def ft_harvest_total() -> None:
    days = 0
    total = 0
    while (days < 3):
        print(f"Day {days+1} harvest: ")
        total += int(input())
        days += 1
    print(f"Total harvest: {total}")


ft_harvest_total()
