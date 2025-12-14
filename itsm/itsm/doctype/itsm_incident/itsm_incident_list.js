// Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

frappe.listview_settings['ITSM Incident'] = {
	get_indicator: function(doc) {
		// Status indicators
		var status_color = {
			"New": "blue",
			"In Progress": "orange",
			"On Hold": "yellow",
			"Resolved": "green",
			"Closed": "gray",
			"Cancelled": "red"
		};
		return [__(doc.status), status_color[doc.status], "status,=," + doc.status];
	},
	
	onload: function(listview) {
		// Add bulk actions
		listview.page.add_menu_item(__("Assign to Me"), function() {
			let selected = listview.get_checked_items();
			if (selected.length > 0) {
				frappe.call({
					method: "itsm.itsm.doctype.itsm_incident.itsm_incident.bulk_assign",
					args: {
						incidents: selected,
						user: frappe.session.user
					},
					callback: function() {
						listview.refresh();
						frappe.show_alert(__("Incidents assigned successfully"));
					}
				});
			}
		});
	},
	
	// Add priority-based formatting
	formatters: {
		priority: function(value) {
			if (value === "Critical") {
				return '<span class="indicator-pill red">' + value + '</span>';
			} else if (value === "High") {
				return '<span class="indicator-pill orange">' + value + '</span>';
			} else if (value === "Medium") {
				return '<span class="indicator-pill yellow">' + value + '</span>';
			} else {
				return '<span class="indicator-pill gray">' + value + '</span>';
			}
		}
	}
};
