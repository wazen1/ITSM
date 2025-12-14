# Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import now_datetime, time_diff_in_hours
from frappe.model.mapper import get_mapped_doc

class ITSMIncident(Document):
	def validate(self):
		self.calculate_priority()
		
	def on_insert(self):
		# Auto-assign to team based on location
		if self.location and not self.assignment_group:
			self.auto_assign_by_location()
		
	def before_save(self):
		# Auto-set resolved date when status changes to Resolved
		if self.status == "Resolved" and not self.resolved_date:
			self.resolved_by = frappe.session.user
			self.resolved_date = now_datetime()
			if self.reported_date:
				self.resolution_time = time_diff_in_hours(self.resolved_date, self.reported_date)
		
		# Auto-set closed date when status changes to Closed
		if self.status == "Closed" and not self.closed_date:
			self.closed_by = frappe.session.user
			self.closed_date = now_datetime()
			
	def calculate_priority(self):
		"""Calculate priority based on Impact and Urgency (ServiceNow style)"""
		priority_matrix = {
			("High", "High"): "Critical",
			("High", "Medium"): "High",
			("High", "Low"): "Medium",
			("Medium", "High"): "High",
			("Medium", "Medium"): "Medium",
			("Medium", "Low"): "Low",
			("Low", "High"): "Medium",
			("Low", "Medium"): "Low",
			("Low", "Low"): "Low"
		}
		
		if self.impact and self.urgency:
			calculated_priority = priority_matrix.get((self.impact, self.urgency), "Medium")
			if not self.priority or self.priority != calculated_priority:
				self.priority = calculated_priority
	
	def auto_assign_by_location(self):
		"""Auto-assign incident to team that covers this location"""
		if not self.location:
			return
		
		# Find team that covers this location
		team = frappe.db.sql("""
			SELECT parent as team_name
			FROM `tabITSM Team Location Coverage`
			WHERE location = %s
			AND EXISTS (
				SELECT 1 FROM `tabITSM Team` t
				WHERE t.name = parent
				AND t.is_active = 1
			)
			LIMIT 1
		""", self.location)
		
		if team:
			self.assignment_group = team[0][0]
			frappe.msgprint(f"Auto-assigned to team: {self.assignment_group} based on location")
		else:
			# Try to find team by primary location
			team = frappe.db.get_value("ITSM Team", {
				"primary_location": self.location,
				"is_active": 1
			})
			if team:
				self.assignment_group = team
				frappe.msgprint(f"Auto-assigned to team: {self.assignment_group} based on primary location")


@frappe.whitelist()
def make_problem(source_name, target_doc=None):
	"""Create a Problem from an Incident"""
	
	def set_missing_values(source, target):
		target.opened_by = frappe.session.user
		target.opened_date = now_datetime()
	
	doclist = get_mapped_doc("ITSM Incident", source_name, {
		"ITSM Incident": {
			"doctype": "ITSM Problem",
			"field_map": {
				"subject": "subject",
				"description": "description",
				"priority": "priority",
				"category": "category",
				"subcategory": "subcategory",
				"configuration_item": "configuration_item",
				"assigned_to": "assigned_to",
				"assignment_group": "assignment_group"
			}
		}
	}, target_doc, set_missing_values)
	
	return doclist


@frappe.whitelist()
def bulk_assign(incidents, user):
	"""Bulk assign incidents to a user"""
	incidents = frappe.parse_json(incidents)
	
	for incident in incidents:
		doc = frappe.get_doc("ITSM Incident", incident)
		doc.assigned_to = user
		if doc.status == "New":
			doc.status = "In Progress"
		doc.save(ignore_permissions=True)
	
	frappe.db.commit()
	
	return True
