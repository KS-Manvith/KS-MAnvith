import tkinter as tk
from tkinter import ttk, messagebox

# --- Core Classes ---
class MainEntity:
    fleet_database = {
        'TOYOTA': {
            7: [('Fortuner', 80), ('Innova Crysta', 55), ('Rumion', 45)],
            5: [('Etios', 45), ('Glanza', 37), ('Urban Cruiser', 48)]
        },
        'MARUTHI SUZUKI': {
            7: [('Ertiga', 45), ('XL6', 45), ('Grand Vitara (3-Row)', 45)],
            5: [('Swift', 37), ('Dzire', 37), ('Baleno', 37), ('Brezza', 48)]
        },
        'MAHINDRA': {
            7: [('Scorpio-N', 57), ('XUV700', 60), ('Bolero', 60), ('Thar Roxx', 57)],
            5: [('XUV3XO', 42), ('Thar (3-Door)', 57)]
        },
        'TATA': {
            7: [('Safari', 50), ('Hexa', 60)],
            5: [('Harrier', 50), ('Nexon', 44), ('Altroz', 37), ('Tiago', 35)]
        },
        'HYUNDAI': {
            7: [('Alcazar', 50)],
            5: [('Creta', 50), ('Verna', 45), ('i20', 37), ('Venue', 45)]
        },
        'KIA': {
            7: [('Carens', 45), ('Carnival', 60)],
            5: [('Seltos', 50), ('Sonet', 45)]
        },
        'HONDA': {
            7: [('BR-V', 42)],
            5: [('City', 40), ('Amaze', 35), ('Elevate', 40)]
        }
    }

    RENTAL_RATES = {5: 2000.0, 7: 3500.0}
    PETROL_PRICE_PER_LITRE = 100.0

    def __init__(self, company):
        self.company = company.upper().strip()


class SupportingEntity(MainEntity):
    def __init__(self, company, seater):
        super().__init__(company)
        self.seater = seater

    def check_availability(self):
        if self.company in self.fleet_database:
            brand_options = self.fleet_database[self.company]
            if self.seater in brand_options:
                return brand_options[self.seater]
        return None

    def get_rental_rate(self):
        return self.RENTAL_RATES.get(self.seater, 2000.0)


# --- Tkinter GUI ---
def show_results():
    name = entry_name.get().strip()
    phone = entry_phone.get().strip()
    company = combo_brand.get().strip()
    try:
        seats = int(combo_seats.get())
    except ValueError:
        messagebox.showerror("Error", "Please select valid seating capacity (5 or 7).")
        return

    rental_search = SupportingEntity(company, seats)
    matching_cars = rental_search.check_availability()
    rental_rate = rental_search.get_rental_rate()

    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, f"Customer Name : {name}\n")
    result_text.insert(tk.END, f"Contact No.   : {phone}\n")
    result_text.insert(tk.END, f"Brand Selected: {company}\n")
    result_text.insert(tk.END, f"Seats Required: {seats} Seater\n")
    result_text.insert(tk.END, f"Rental Rate   : Rs. {rental_rate}/day\n\n")

    if matching_cars:
        result_text.insert(tk.END, "Matching Vehicles Available:\n")
        for car_name, tank_capacity in matching_cars:
            full_tank_cost = tank_capacity * rental_search.PETROL_PRICE_PER_LITRE
            result_text.insert(tk.END, f"- {car_name} | {tank_capacity} L | Rs. {full_tank_cost:.2f}\n")
    else:
        result_text.insert(tk.END, "X Sorry! No matching cars found.\n")


root = tk.Tk()
root.title("Vehicle Rental System")

# Customer Details
tk.Label(root, text="Customer Name:").grid(row=0, column=0, sticky="w")
entry_name = tk.Entry(root)
entry_name.grid(row=0, column=1)

tk.Label(root, text="Contact Number:").grid(row=1, column=0, sticky="w")
entry_phone = tk.Entry(root)
entry_phone.grid(row=1, column=1)

# Vehicle Details
tk.Label(root, text="Car Brand:").grid(row=2, column=0, sticky="w")
combo_brand = ttk.Combobox(root, values=list(MainEntity.fleet_database.keys()))
combo_brand.grid(row=2, column=1)

tk.Label(root, text="Seating Capacity:").grid(row=3, column=0, sticky="w")
combo_seats = ttk.Combobox(root, values=["5", "7"])
combo_seats.grid(row=3, column=1)

# Button
tk.Button(root, text="Get Rental Estimate", command=show_results).grid(row=4, column=0, columnspan=2, pady=10)

# Results
result_text = tk.Text(root, width=60, height=15)
result_text.grid(row=5, column=0, columnspan=2)

root.mainloop()
