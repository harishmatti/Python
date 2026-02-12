#Let’s say you want to simulate a KSRTC bus seat booking system.
#The bus has 5 available seats. Each time a seat is booked, the available seats decrease.
seat1 =5
while seat1 > 0:
   seat=input(f"BOOK ur seat now only {seat1} seats are remaining by (yes/no)")
   if seat.lower() == "yes":
    print("Seat is booked")
    seat1 -=1
   else :
    print("No seat is booked")
print("All seat are booked ")
print("Happy journey for all who are travelling today")