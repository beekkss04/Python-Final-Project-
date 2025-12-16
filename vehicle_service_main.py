from vehicle_class import Vehicle

print("---  Vehicle Service Tracker  ---")
reg_no_input = input("Enter vehicle registration number: ")
vehicle = Vehicle(reg_no_input)

while True:
    print("\n1. Add Service")
    print("2. Show Total Cost")
    print("3. Show Next Service Due")
    print("4. Save Data")
    print("5. Show Mileage Chart")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        d = input("Enter date (YYYY-MM-DD): ")
        m = int(input("Enter mileage: "))
        c = float(input("Enter cost: "))
        vehicle.log_service(d, m, c)

    elif choice == "2":
        print(f" Total Spent: Rs.{vehicle.total_cost()}")

    elif choice == "3":
        print(f" Next Service Due: {vehicle.next_service_due()} km")

    elif choice == "4":
        vehicle.save_data()

    elif choice == "5":
        vehicle.show_chart()

    elif choice == "6":
        print("Exiting...")
        break
    else:
        print("Invalid choice.")
