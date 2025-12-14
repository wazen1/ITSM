# Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class ITSMAsset(Document):
	def validate(self):
		# Sync with ERPNext Asset if enabled
		if self.sync_with_erpnext and self.erpnext_asset:
			self.sync_from_erpnext_asset()
	
	def sync_from_erpnext_asset(self):
		"""Sync data from linked ERPNext Asset"""
		if not self.erpnext_asset:
			return
		
		try:
			erpnext_asset = frappe.get_doc("Asset", self.erpnext_asset)
			
			# Sync common fields
			if not self.asset_name:
				self.asset_name = erpnext_asset.asset_name
			
			if not self.purchase_date and erpnext_asset.purchase_date:
				self.purchase_date = erpnext_asset.purchase_date
			
			if not self.location and erpnext_asset.location:
				self.location = erpnext_asset.location
			
			if not self.department and erpnext_asset.department:
				self.department = erpnext_asset.department
			
			# Sync status
			if erpnext_asset.status:
				status_map = {
					"Submitted": "Active",
					"Partially Depreciated": "Active",
					"Fully Depreciated": "Active",
					"Sold": "Retired",
					"Scrapped": "Retired",
					"Draft": "Inactive"
				}
				erpnext_status = status_map.get(erpnext_asset.status, "Active")
				if not self.status or self.status == "Active":
					self.status = erpnext_status
			
		except Exception as e:
			frappe.log_error(f"Error syncing ITSM Asset with ERPNext Asset: {str(e)}")
	
	def after_insert(self):
		# Create ERPNext Asset if needed
		if self.sync_with_erpnext and not self.erpnext_asset:
			self.create_erpnext_asset()
	
	def create_erpnext_asset(self):
		"""Create a corresponding ERPNext Asset"""
		try:
			# Check if Asset Item exists or create one
			asset_item = self.get_or_create_asset_item()
			
			if asset_item:
				erpnext_asset = frappe.get_doc({
					"doctype": "Asset",
					"asset_name": self.asset_name,
					"item_code": asset_item,
					"company": frappe.defaults.get_defaults().get("company"),
					"purchase_date": self.purchase_date,
					"location": self.location,
					"department": self.department,
					"custodian": self.assigned_to
				})
				erpnext_asset.insert(ignore_permissions=True)
				
				# Link back to ITSM Asset
				self.db_set("erpnext_asset", erpnext_asset.name)
				
				frappe.msgprint(f"Created ERPNext Asset: {erpnext_asset.name}")
		except Exception as e:
			frappe.log_error(f"Error creating ERPNext Asset: {str(e)}")
	
	def get_or_create_asset_item(self):
		"""Get or create an Item for the asset"""
		# Create item name based on asset type and model
		item_name = f"{self.asset_type}"
		if self.model:
			item_name += f" - {self.model}"
		
		# Check if item exists
		if not frappe.db.exists("Item", item_name):
			try:
				item = frappe.get_doc({
					"doctype": "Item",
					"item_code": item_name,
					"item_name": item_name,
					"item_group": "Asset",
					"stock_uom": "Nos",
					"is_fixed_asset": 1,
					"is_stock_item": 0
				})
				item.insert(ignore_permissions=True)
				return item.name
			except Exception as e:
				frappe.log_error(f"Error creating Item: {str(e)}")
				return None
		
		return item_name


@frappe.whitelist()
def sync_from_erpnext(itsm_asset_name):
	"""Manually sync an ITSM Asset from its linked ERPNext Asset"""
	itsm_asset = frappe.get_doc("ITSM Asset", itsm_asset_name)
	itsm_asset.sync_from_erpnext_asset()
	itsm_asset.save()
	frappe.msgprint("Synced successfully from ERPNext Asset")


@frappe.whitelist()
def create_itsm_asset_from_erpnext(erpnext_asset_name):
	"""Create an ITSM Asset from an ERPNext Asset"""
	erpnext_asset = frappe.get_doc("Asset", erpnext_asset_name)
	
	# Check if ITSM Asset already exists
	existing = frappe.db.exists("ITSM Asset", {"erpnext_asset": erpnext_asset_name})
	if existing:
		frappe.msgprint(f"ITSM Asset already exists: {existing}")
		return existing
	
	# Determine asset type from item group or default
	asset_type = "Computer"  # Default
	if erpnext_asset.item_name:
		if "laptop" in erpnext_asset.item_name.lower():
			asset_type = "Laptop"
		elif "server" in erpnext_asset.item_name.lower():
			asset_type = "Server"
		elif "printer" in erpnext_asset.item_name.lower():
			asset_type = "Printer"
	
	# Create ITSM Asset
	itsm_asset = frappe.get_doc({
		"doctype": "ITSM Asset",
		"asset_name": erpnext_asset.asset_name,
		"asset_type": asset_type,
		"status": "Active",
		"erpnext_asset": erpnext_asset.name,
		"sync_with_erpnext": 1,
		"purchase_date": erpnext_asset.purchase_date,
		"location": erpnext_asset.location,
		"department": erpnext_asset.department,
		"assigned_to": erpnext_asset.custodian
	})
	itsm_asset.insert(ignore_permissions=True)
	
	frappe.msgprint(f"Created ITSM Asset: {itsm_asset.name}")
	return itsm_asset.name
