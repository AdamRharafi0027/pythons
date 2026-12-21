def ft_water_reminder() -> None:
    print("Days since last watering: ")
    days = int(input())
    if days > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")


ft_water_reminder()
