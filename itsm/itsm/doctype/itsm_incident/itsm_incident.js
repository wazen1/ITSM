// Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

frappe.ui.form.on('ITSM Incident', {
	refresh: function(frm) {
		// Add custom buttons
		if (frm.doc.status === "New" || frm.doc.status === "In Progress") {
			frm.add_custom_button(__('Resolve'), function() {
				frm.set_value('status', 'Resolved');
				frm.save();
			}, __('Actions'));
		}
		
		if (frm.doc.status === "Resolved") {
			frm.add_custom_button(__('Close'), function() {
				frm.set_value('status', 'Closed');
				frm.save();
			}, __('Actions'));
			
			frm.add_custom_button(__('Reopen'), function() {
				frm.set_value('status', 'In Progress');
				frm.save();
			}, __('Actions'));
		}
		
		// Add button to create Problem from Incident
		if (!frm.is_new()) {
			frm.add_custom_button(__('Create Problem'), function() {
				frappe.model.open_mapped_doc({
					method: "itsm.itsm.doctype.itsm_incident.itsm_incident.make_problem",
					frm: frm
				});
			});
		}
		
		// Set color indicator based on priority
		if (frm.doc.priority === "Critical") {
			frm.dashboard.set_headline_alert(__('Critical Priority - Immediate Action Required'), 'red');
		} else if (frm.doc.priority === "High") {
			frm.dashboard.set_headline_alert(__('High Priority'), 'orange');
		}
	},
	
	impact: function(frm) {
		// Auto-calculate priority based on impact and urgency
		calculate_priority(frm);
	},
	
	urgency: function(frm) {
		// Auto-calculate priority based on impact and urgency
		calculate_priority(frm);
	},
	
	status: function(frm) {
		// Auto-assign to current user when status changes to In Progress
		if (frm.doc.status === "In Progress" && !frm.doc.assigned_to) {
			frm.set_value('assigned_to', frappe.session.user);
		}
	}
});

function calculate_priority(frm) {
	if (frm.doc.impact && frm.doc.urgency) {
		let priority_matrix = {
			"High-High": "Critical",
			"High-Medium": "High",
			"High-Low": "Medium",
			"Medium-High": "High",
			"Medium-Medium": "Medium",
			"Medium-Low": "Low",
			"Low-High": "Medium",
			"Low-Medium": "Low",
			"Low-Low": "Low"
		};
		
		let key = frm.doc.impact + "-" + frm.doc.urgency;
		let calculated_priority = priority_matrix[key] || "Medium";
		
		if (frm.doc.priority !== calculated_priority) {
			frm.set_value('priority', calculated_priority);
		}
	}
}
