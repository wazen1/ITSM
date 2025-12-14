// Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

frappe.ui.form.on('ITSM Knowledge Article', {
	refresh: function(frm) {
		// Add custom buttons
		if (frm.doc.status === "Draft") {
			frm.add_custom_button(__('Submit for Review'), function() {
				frm.set_value('status', 'In Review');
				frm.save();
			}, __('Actions'));
		}
		
		if (frm.doc.status === "In Review" && frappe.user.has_role("System Manager")) {
			frm.add_custom_button(__('Publish'), function() {
				frm.set_value('status', 'Published');
				frm.set_value('published', 1);
				frm.save();
			}, __('Actions'));
			
			frm.add_custom_button(__('Send Back to Draft'), function() {
				frm.set_value('status', 'Draft');
				frm.save();
			}, __('Actions'));
		}
		
		if (frm.doc.status === "Published") {
			frm.add_custom_button(__('Archive'), function() {
				frm.set_value('status', 'Archived');
				frm.set_value('published', 0);
				frm.save();
			}, __('Actions'));
		}
		
		// Show stats
		if (!frm.is_new() && frm.doc.views > 0) {
			let helpful_rate = 0;
			let total_feedback = frm.doc.helpful_count + frm.doc.not_helpful_count;
			if (total_feedback > 0) {
				helpful_rate = (frm.doc.helpful_count / total_feedback * 100).toFixed(1);
			}
			
			frm.dashboard.add_indicator(__('Views: {0}', [frm.doc.views]), 'blue');
			if (total_feedback > 0) {
				frm.dashboard.add_indicator(__('Helpful Rate: {0}%', [helpful_rate]), 'green');
			}
		}
	}
});
