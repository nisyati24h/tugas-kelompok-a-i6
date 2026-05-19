# SMART PARKING SYSTEM
# Implementasi Planning menggunakan konsep GPS

# ===============================
# INITIAL STATE
# ===============================

parking_slots = {
    "A1": "occupied",
    "A2": "occupied",
    "A3": "empty",
    "A4": "occupied",
    "A5": "empty"
}

initial_state = "Vehicle entering parking area"
goal_state = "Vehicle parked successfully"

print("Initial State :", initial_state)
print("Status Slot Parkir :", parking_slots)


# ===============================
# OPERATOR (GPS ACTION)
# ===============================

def scan_parking(slots):
    print("\nScanning parking slots...")
    empty_slots = []

    for slot, status in slots.items():
        if status == "empty":
            empty_slots.append(slot)

    return empty_slots


def choose_slot(empty_slots):
    if empty_slots:
        chosen = empty_slots[0]
        print("Slot ditemukan :", chosen)
        return chosen
    else:
        print("Tidak ada slot kosong")
        return None


def park_vehicle(slots, slot):
    if slot:
        slots[slot] = "occupied"
        print("Kendaraan parkir di slot", slot)
        return True
    return False


# ===============================
# GPS PROCESS
# ===============================

empty_slots = scan_parking(parking_slots)

selected_slot = choose_slot(empty_slots)

success = park_vehicle(parking_slots, selected_slot)


# ===============================
# GOAL STATE CHECK
# ===============================

if success:
    print("\nGoal State :", goal_state)
else:
    print("\nGoal tidak tercapai")

print("\nStatus Slot Parkir Terbaru :", parking_slots)