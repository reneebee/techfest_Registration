# TechFest Registration System
# Author: Renee Bersamin of APPDAET BTCS0

print("Welcome to SMIT TechFest!")
print("Event organized by Renee Bersamin of APPDAET BTCS0\n")

# Task 1: Registration Setup
try:
    num_participants = int(input("How many participants will register? "))
except ValueError:
    print("Invalid input. Please enter a number.")
    exit()

if num_participants <= 0:
    print("Invalid number of participants.")
    exit()

participants = []

# Task 2: Collect Participant Information
for i in range(num_participants):
    name = input("Enter participant name: ")
    track = input("Enter chosen track: ")
    participants.append({"name": name, "track": track})

print("\nRegistered Participants:")
for i, p in enumerate(participants, start=1):
    print(f"{i}. {p['name']} - {p['track']}")

# Task 3: Track Diversity Report
unique_tracks = {p['track'] for p in participants}

if len(unique_tracks) < 2:
    print("\nNot enough variety in tracks.")
else:
    print("\nTracks offered in this event:")
    print(", ".join(unique_tracks))

# Task 4: Duplicate Name Detection
names_seen = set()
duplicates = set()

for p in participants:
    if p['name'] in names_seen:
        duplicates.add(p['name'])
    else:
        names_seen.add(p['name'])

if duplicates:
    for name in duplicates:
        print(f"\nDuplicate name found: {name}")
else:
    print("\nNo duplicate names.")

# Task 5: Track Summary Report
track_summary = {}

for p in participants:
    track = p['track']
    track_summary[track] = track_summary.get(track, 0) + 1

print("\nParticipants per track:")
for track, count in track_summary.items():
    print(f"{track}: {count}")
