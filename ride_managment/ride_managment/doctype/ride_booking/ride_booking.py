# Copyright (c) 2025, Nirav and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class RideBooking(Document):
	def before_save(self):
		service_amount = self.get_service_amount()
		self.total_amount = (self.price_per_km * self.estimated_km) + service_amount

	def get_service_amount(self):
		service_amount = 0 
		if len(self.services) > 0:
			for service in self.services:
				service_amount += service.amount
		return service_amount