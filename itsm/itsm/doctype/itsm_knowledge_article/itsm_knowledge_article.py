# Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import now_datetime

class ITSMKnowledgeArticle(Document):
	def before_save(self):
		# Auto-set published date when status changes to Published
		if self.status == "Published" and not self.published_date:
			self.published_date = now_datetime()
			self.published = 1
		
		# Unpublish if status changes from Published
		if self.status != "Published" and self.published:
			self.published = 0
	
	def increment_views(self):
		"""Increment the view count"""
		frappe.db.set_value(self.doctype, self.name, "views", self.views + 1)
	
	def mark_helpful(self):
		"""Mark article as helpful"""
		frappe.db.set_value(self.doctype, self.name, "helpful_count", self.helpful_count + 1)
	
	def mark_not_helpful(self):
		"""Mark article as not helpful"""
		frappe.db.set_value(self.doctype, self.name, "not_helpful_count", self.not_helpful_count + 1)
