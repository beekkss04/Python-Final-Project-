import matplotlib.pyplot as plt

def validate_service(func):
    def wrapper(self, date, mileage, cost):
        if mileage <= self.last_mileage:
            print(f"Mileage ({mileage}) must be higher than last service ({self.last_mileage}).")
            return
        if cost <= 0:
            print("Cost must be positive.")
            return
        return func(self, date, mileage, cost)
    return wrapper

def plot_mileage(vehicle_obj):
    if not vehicle_obj.services:
        print("No data to plot.")
        return

    dates = [s["date"] for s in vehicle_obj.services]
    mileages = [s["mileage"] for s in vehicle_obj.services]

    plt.figure(figsize=(8, 5))
    plt.plot(dates, mileages, marker="o", color="blue")
    plt.xlabel("Date")
    plt.ylabel("Mileage (km)")
    plt.title(f"Service History for {vehicle_obj.reg_no}")
    plt.grid(True)
    plt.show()
