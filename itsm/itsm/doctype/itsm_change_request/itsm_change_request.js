// Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

frappe.ui.form.on('ITSM Change Request', {
	refresh: function(frm) {
		// Add custom buttons based on status
		if (frm.doc.status === "Draft") {
			frm.add_custom_button(__('Submit for Approval'), function() {
				frm.set_value('status', 'Pending Approval');
				frm.set_value('approval_status', 'Pending');
				frm.save();
			}, __('Actions'));
		}
		
		if (frm.doc.status === "Pending Approval" && frappe.user.has_role("System Manager")) {
			frm.add_custom_button(__('Approve'), function() {
				frm.set_value('approval_status', 'Approved');
				frm.set_value('status', 'Approved');
				frm.save();
			}, __('Actions'));
			
			frm.add_custom_button(__('Reject'), function() {
				frm.set_value('approval_status', 'Rejected');
				frm.set_value('status', 'Rejected');
				frm.save();
			}, __('Actions'));
		}
		
		if (frm.doc.status === "Approved") {
			frm.add_custom_button(__('Schedule'), function() {
				frm.set_value('status', 'Scheduled');
				frm.save();
			}, __('Actions'));
		}
		
		if (frm.doc.status === "Scheduled") {
			frm.add_custom_button(__('Start Implementation'), function() {
				frm.set_value('status', 'Implementing');
				frm.set_value('actual_start_date', frappe.datetime.now_datetime());
				frm.save();
			}, __('Actions'));
		}
		
		if (frm.doc.status === "Implementing") {
			frm.add_custom_button(__('Mark Complete'), function() {
				frm.set_value('status', 'Completed');
				frm.set_value('actual_end_date', frappe.datetime.now_datetime());
				frm.save();
			}, __('Actions'));
		}
		
		if (frm.doc.status === "Completed") {
			frm.add_custom_button(__('Close'), function() {
				frm.set_value('status', 'Closed');
				frm.save();
			}, __('Actions'));
		}
		
		// Set color indicator based on change type and risk
		if (frm.doc.change_type === "Emergency") {
			frm.dashboard.set_headline_alert(__('Emergency Change - Immediate Action Required'), 'red');
		} else if (frm.doc.risk === "High") {
			frm.dashboard.set_headline_alert(__('High Risk Change'), 'orange');
		}
	}
});
