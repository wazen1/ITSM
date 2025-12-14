// Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

frappe.ui.form.on('ITSM Asset', {
	refresh: function(frm) {
		// Add button to sync from ERPNext Asset
		if (frm.doc.erpnext_asset && !frm.is_new()) {
			frm.add_custom_button(__('Sync from ERPNext Asset'), function() {
				frappe.call({
					method: 'itsm.itsm.doctype.itsm_asset.itsm_asset.sync_from_erpnext',
					args: {
						itsm_asset_name: frm.doc.name
					},
					callback: function(r) {
						frm.reload_doc();
					}
				});
			}, __('Actions'));
			
			// Add button to open ERPNext Asset
			frm.add_custom_button(__('View ERPNext Asset'), function() {
				frappe.set_route('Form', 'Asset', frm.doc.erpnext_asset);
			}, __('Actions'));
		}
		
		// Show indicator if linked to ERPNext
		if (frm.doc.erpnext_asset) {
			frm.dashboard.add_indicator(__('Linked to ERPNext Asset: {0}', [frm.doc.erpnext_asset]), 'green');
		}
		
		// Show warning if sync is enabled but no ERPNext asset
		if (frm.doc.sync_with_erpnext && !frm.doc.erpnext_asset && !frm.is_new()) {
			frm.dashboard.set_headline_alert(
				__('Sync enabled but no ERPNext Asset linked. Save to create one.'), 
				'orange'
			);
		}
	},
	
	erpnext_asset: function(frm) {
		// When ERPNext Asset is selected, offer to sync
		if (frm.doc.erpnext_asset && frm.doc.sync_with_erpnext) {
			frappe.msgprint({
				title: __('Sync Data'),
				message: __('Do you want to sync data from the selected ERPNext Asset?'),
				primary_action: {
					label: __('Yes, Sync Now'),
					action: function() {
						frappe.call({
							method: 'itsm.itsm.doctype.itsm_asset.itsm_asset.sync_from_erpnext',
							args: {
								itsm_asset_name: frm.doc.name
							},
							callback: function(r) {
								frm.reload_doc();
							}
						});
					}
				}
			});
		}
	},
	
	sync_with_erpnext: function(frm) {
		// Show info when sync is enabled
		if (frm.doc.sync_with_erpnext) {
			frappe.msgprint({
				title: __('Sync Enabled'),
				message: __('When you save this asset, it will sync with ERPNext Asset module for financial tracking and depreciation.'),
				indicator: 'blue'
			});
		}
	}
});
