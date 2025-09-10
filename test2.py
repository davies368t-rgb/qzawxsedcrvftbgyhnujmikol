wheels=int(input("how many wheels are there: "))

if wheels==2:
    print("what type of 2 wheeler? (scooter/bike)")
    vehicle=input()
elif wheels==3:
    print("tricycle")
elif wheels==4:
    print("what type of 4 wheeler? (car/van/skateboard/bus)")
    vehicle=input()
elif wheels==6:
    print("truck")
    vehicle=input()
else:
    print("invalid choice")
print(vehicle)