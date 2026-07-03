# Copyright (c) 2026, riya@citrusleaf.in and contributors
# For license information, please see license.txt

from frappe.model.document import Document
import frappe

#total amount will be Total Amount = Flight Price + Sum of amounts of all the add-ons
 
class AirplaneTicket(Document):
	def before_save(self):
		calculate_total_amount(self)
		
#total amount will be Total Amount = Flight Price + Sum of amounts of all the add-ons
def calculate_total_amount(self):
	self.total_amount=self.flight_price+sum(i.amount for i in self.add_ons)

# prevent the submission of the Airplane Ticket document if the status is not equal to Boarded.
def on_submit(doc, method=None):
    if doc.status != "Boarded":
        frappe.throw("Only tickets with status 'Boarded' can be submitted.")


    def before_insert(self):
        seat_number = random.randint(1, 99)
        seat_letter = random.choice(["A", "B", "C", "D", "E"])
        self.seat = f"{seat_number}{seat_letter}"