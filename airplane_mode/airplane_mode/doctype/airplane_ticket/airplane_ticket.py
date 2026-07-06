# Copyright (c) 2026, riya@citrusleaf.in and contributors
# For license information, please see license.txt
import random
from frappe.model.document import Document
import frappe

# total amount will be Total Amount = Flight Price + Sum of amounts of all the add-ons
class AirplaneTicket(Document):
    def before_insert(self):
        self.assign_seat()
        self.validate_capacity()

    def before_save(self):
        self.calculate_total_amount()

    def calculate_total_amount(self):
        self.total_amount = self.flight_price + sum(i.amount for i in self.add_ons)

    def assign_seat(self):
        seat_number = random.randint(1, 99)
        seat_letter = random.choice(["A", "B", "C", "D", "E"])
        self.seat = f"{seat_number}{seat_letter}"

    def validate_capacity(self):
        airplane = frappe.db.get_value(
            "Airplane Flight",
            self.flight,
            "airplane"
        )

        capacity = frappe.db.get_value(
            "Airplane",
            airplane,
            "capacity"
        )

        booked = frappe.db.count(
            "Airplane Ticket",
            {"flight": self.flight}
        )

        if booked >= capacity:
            frappe.throw("No seats available for this flight.")

# prevent the submission of the Airplane Ticket document if the status is not equal to Boarded.
def on_submit(doc, method=None):
    if doc.status != "Boarded":
        frappe.throw("Only tickets with status 'Boarded' can be submitted.")
