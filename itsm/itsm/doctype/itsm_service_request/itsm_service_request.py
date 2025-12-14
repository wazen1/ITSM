# Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import now_datetime

class ITSMServiceRequest(Document):
	def validate(self):
		# Set approval status based on requires_approval flag
		if self.requires_approval and self.approval_status == "Not Required":
			self.approval_status = "Pending"
		elif not self.requires_approval and self.approval_status == "Pending":
			self.approval_status = "Not Required"
	
	def before_save(self):
		# Auto-set approval date
		if self.approval_status == "Approved" and not self.approved_date:
			self.approved_by = frappe.session.user
			self.approved_date = now_datetime()
			if self.status == "Pending Approval":
				self.status = "Approved"
		
		# Auto-set fulfilled date
		if self.status == "Fulfilled" and not self.fulfilled_date:
			self.fulfilled_by = frappe.session.user
			self.fulfilled_date = now_datetime()
		
		# Auto-set closed date
		if self.status == "Closed" and not self.closed_date:
			self.closed_by = frappe.session.user
			self.closed_date = now_datetime()
