import tkinter as tk
from tkinter import ttk, messagebox

class RestaurantOrderManagement:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management App")

        self.menu_items = {
            "FRIES MEAL": 2, "LUNCH MEAL": 2, "BURGER MEAL": 3,
            "PIZZA MEAL": 4, "CHEESE BURGER": 2.5, "DRINKS": 1,
            "BEVERAGES": 2, "SALAD": 3.5, "ICE CREAM": 1.5, "CHICKEN WINGS": 5
        }

        # Define exchange rates relative to 1 USD
        self.rates = {
            "USD": 1.0,
            "INR": 82.0,
            "EUR": 0.92,
            "GBP": 0.74,
            "JPY": 150.0
        }

        self.currency_symbols = {"USD": "$", "INR": "₹", "EUR": "€", "GBP": "£", "JPY": "¥"}

        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Menu GUI Setup
        self.menu_labels = {}
        self.menu_quantities = {}
        for i, (item, price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(frame, text=f"{item} (${price}):", font=("Arial", 12))
            label.grid(row=i, column=0, padx=10, pady=2, sticky="w")
            self.menu_labels[item] = label
            q_entry = ttk.Entry(frame, width=10)
            q_entry.grid(row=i, column=1, padx=10, pady=2)
            self.menu_quantities[item] = q_entry

        # Currency Selection
        self.currency_var = tk.StringVar(value="USD")
        ttk.Label(frame, text="Currency:").grid(row=len(self.menu_items)+1, column=0, pady=10)
        
        # Dropdown now uses the keys from our rates dictionary
        self.currency_dropdown = ttk.Combobox(frame, textvariable=self.currency_var, 
                                            state="readonly", values=list(self.rates.keys()))
        self.currency_dropdown.grid(row=len(self.menu_items)+1, column=1, pady=10)
        self.currency_var.trace("w", self.update_menu_prices)

        ttk.Button(frame, text="Place Order", command=self.place_order).grid(row=len(self.menu_items)+2, columnspan=2, pady=10)

    def update_menu_prices(self, *args):
        currency = self.currency_var.get()
        rate = self.rates[currency]
        symbol = self.currency_symbols.get(currency, "$")
        for item, label in self.menu_labels.items():
            price = self.menu_items[item] * rate
            label.config(text=f"{item} ({symbol}{price:.2f}):")

    def place_order(self):
        total_cost = 0
        currency = self.currency_var.get()
        rate = self.rates[currency]
        symbol = self.currency_symbols.get(currency, "$")
        summary = "Order Summary:\n"

        for item, entry in self.menu_quantities.items():
            q = entry.get()
            if q.isdigit() and int(q) > 0:
                cost = int(q) * self.menu_items[item] * rate
                total_cost += cost
                summary += f"{item}: {q} = {symbol}{cost:.2f}\n"

        if total_cost > 0:
            messagebox.showinfo("Order Placed", f"{summary}\nTotal: {symbol}{total_cost:.2f}")
        else:
            messagebox.showerror("Error", "Please enter a valid quantity.")

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x550")
    app = RestaurantOrderManagement(root)
    root.mainloop()