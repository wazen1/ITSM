# Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils.nestedset import NestedSet

class ITSMLocation(NestedSet):
	def validate(self):
		# Auto-set is_group if location has children
		if self.location_type in ["Region", "Country", "State/Province", "City"]:
			self.is_group = 1
		
		# Inherit region and country from parent
		if self.parent_location:
			parent = frappe.get_doc("ITSM Location", self.parent_location)
			if not self.region and parent.region:
				self.region = parent.region
			if not self.country and parent.country:
				self.country = parent.country
			if not self.timezone and parent.timezone:
				self.timezone = parent.timezone
	
	def on_update(self):
		NestedSet.on_update(self)
	
	def on_trash(self):
		# Check if location is being used
		linked_docs = self.check_if_linked()
		if linked_docs:
			frappe.throw(f"Cannot delete location. It is linked to: {', '.join(linked_docs)}")
		
		NestedSet.on_trash(self, allow_root_deletion=True)
	
	def check_if_linked(self):
		"""Check if location is used in other doctypes"""
		linked = []
		
		# Check ITSM Asset
		if frappe.db.count("ITSM Asset", {"location": self.name}):
			linked.append("ITSM Asset")
		
		# Check ITSM Incident
		if frappe.db.count("ITSM Incident", {"location": self.name}):
			linked.append("ITSM Incident")
		
		# Check ITSM Service Request
		if frappe.db.count("ITSM Service Request", {"location": self.name}):
			linked.append("ITSM Service Request")
		
		return linked
	
	def get_full_path(self):
		"""Get full hierarchical path"""
		path = [self.location_name]
		current = self
		
		while current.parent_location:
			parent = frappe.get_doc("ITSM Location", current.parent_location)
			path.insert(0, parent.location_name)
			current = parent
		
		return " > ".join(path)
