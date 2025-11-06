print("Welcome to SMIT TechFest!")
print("Event organized by Renee Bersamin of APPDAET BTCS2")

try:
    num_participants = int(input("How many participants will register? "))
except ValueError:
    print("Invalid input. Please enter a number.")
    exit()

if num_participants <= 0:
    print("Invalid number of participants.")
    exit()

participants = []   # list to hold participant data for later tasks


for i in range(num_participants):
    name = input("Enter participant name: ")
    track = input("Enter chosen track: ")
    participants.append({"name": name, "track": track})

print("\nRegistered Participants:")
for idx, p in enumerate(participants, start=1):
    print(f"{idx}. {p['name']} - {p['track']}"

    tracks = {p["track"] for p in participants}

    if len(tracks) < 2:
        print("\nNot enough variety in tracks.")
    else:
        print("\nTracks offered in this event:", ", ".join(tracks))