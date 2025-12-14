# Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import now_datetime

class ITSMProblem(Document):
	def before_save(self):
		# Auto-set resolved date when status changes to Resolved
		if self.status == "Resolved" and not self.resolved_date:
			self.resolved_by = frappe.session.user
			self.resolved_date = now_datetime()
