# Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe import _

def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	return columns, data

def get_columns():
	return [
		{
			"fieldname": "name",
			"label": _("Incident ID"),
			"fieldtype": "Link",
			"options": "ITSM Incident",
			"width": 120
		},
		{
			"fieldname": "subject",
			"label": _("Subject"),
			"fieldtype": "Data",
			"width": 200
		},
		{
			"fieldname": "status",
			"label": _("Status"),
			"fieldtype": "Data",
			"width": 100
		},
		{
			"fieldname": "priority",
			"label": _("Priority"),
			"fieldtype": "Data",
			"width": 100
		},
		{
			"fieldname": "category",
			"label": _("Category"),
			"fieldtype": "Data",
			"width": 120
		},
		{
			"fieldname": "assigned_to",
			"label": _("Assigned To"),
			"fieldtype": "Link",
			"options": "User",
			"width": 150
		},
		{
			"fieldname": "reported_date",
			"label": _("Reported Date"),
			"fieldtype": "Datetime",
			"width": 150
		},
		{
			"fieldname": "resolved_date",
			"label": _("Resolved Date"),
			"fieldtype": "Datetime",
			"width": 150
		},
		{
			"fieldname": "resolution_time",
			"label": _("Resolution Time (Hours)"),
			"fieldtype": "Float",
			"width": 150
		}
	]

def get_data(filters):
	conditions = []
	
	if filters.get("status"):
		conditions.append(f"status = '{filters.get('status')}'")
	
	if filters.get("priority"):
		conditions.append(f"priority = '{filters.get('priority')}'")
	
	if filters.get("category"):
		conditions.append(f"category = '{filters.get('category')}'")
	
	if filters.get("from_date"):
		conditions.append(f"reported_date >= '{filters.get('from_date')}'")
	
	if filters.get("to_date"):
		conditions.append(f"reported_date <= '{filters.get('to_date')}'")
	
	where_clause = " AND ".join(conditions) if conditions else "1=1"
	
	data = frappe.db.sql(f"""
		SELECT
			name,
			subject,
			status,
			priority,
			category,
			assigned_to,
			reported_date,
			resolved_date,
			resolution_time
		FROM
			`tabITSM Incident`
		WHERE
			{where_clause}
		ORDER BY
			reported_date DESC
	""", as_dict=1)
	
	return data
