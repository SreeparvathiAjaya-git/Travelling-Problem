def vehtype(vehicle):
    if vehicle==1:
        return 'Bike'
    elif vehicle==2:
        return 'Car'
    elif vehicle==3:
        return 'Bus'
def fare(vehicle):
    if( vehicle==1):
        if 0<=Distance<=50:
            rate=5
        elif 51<=Distance<=200:
            rate=4
        elif 200<Distance:
            rate=3.5
        fare=Distance*rate
    elif( vehicle==2):
        if 0<=Distance<=50:
            rate=10
        elif 51<=Distance<=200:
            rate=9
        elif 200<Distance:
            rate=8
        fare=rate*Distance
    elif (vehicle==3):
        if 0<=Distance<=50:
            rate=8
        elif 51<=Distance<=200:
            rate=7
        elif 200<Distance:
            rate=6
        fare=rate*Distance
    return fare
name = input ("Enter passenger's name:")
vehicle = int(input (" Enter vehicle type(1 for Bike,2 for Car,3 for Bus):"))
Distance =float( input("Enter the total distance(km):"))
Type = vehtype(vehicle)
Fare = fare(vehicle)
if Fare>1500:
    Discount=Fare*0.05
    TotalFare = Fare - Discount
if Distance>500:
    print("Suggestion:It's better to travel by train or flight for long distances")
print(f"Passenger name ={name}" )
print(f"Type of Vehicle={Type}")
print(f"Total Distance = {Distance}km")
print(f"Base fare = {Fare}")
print(f"Discount = {Discount}")
print(f"Total Fare =₹{TotalFare}")