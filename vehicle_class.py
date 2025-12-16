import csv
import json
import os
from service_utils import validate_service, plot_mileage

class Vehicle:
    def __init__(self, reg_no):
        self.reg_no = reg_no
        self.services = []
        self.last_mileage = 0
        self.csv_file = "service_history.csv"
        self.load_from_csv()

    def load_from_csv(self):
        if not os.path.exists(self.csv_file):
            return 
        try:
            with open(self.csv_file, "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if row["reg_no"] == self.reg_no:
                        self.services.append({
                            "date": row["date"],
                            "mileage": int(row["mileage"]),
                            "cost": float(row["cost"])
                        })
                        if int(row["mileage"]) > self.last_mileage:
                            self.last_mileage = int(row["mileage"])
        except:
            pass

    @validate_service
    def log_service(self, date, mileage, cost):
        self.services.append({
            "date": date,
            "mileage": mileage,
            "cost": cost
        })
        self.last_mileage = mileage
        print("Service added successfully.")

    def total_cost(self):
        if not self.services:
            return 0
        return sum(map(lambda x: x["cost"], self.services))

    def next_service_due(self):
        return self.last_mileage + 5000

    def show_chart(self):
        plot_mileage(self)

    def save_data(self):
        file_exists = os.path.exists(self.csv_file)
        with open(self.csv_file, "a", newline="") as file:
            headers = ["reg_no", "date", "mileage", "cost"]
            writer = csv.DictWriter(file, fieldnames=headers)
            if not file_exists:
                writer.writeheader()
            if self.services:
                last = self.services[-1]
                writer.writerow({
                    "reg_no": self.reg_no,
                    "date": last["date"],
                    "mileage": last["mileage"],
                    "cost": last["cost"]
                })

        summary = {
            "reg_no": self.reg_no,
            "total_spent": self.total_cost(),
            "next_service": self.next_service_due()
        }
        with open("vehicle_summary.json", "w") as f:
            json.dump(summary, f, indent=4)
        print("Data saved.")
