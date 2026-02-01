


// =========================================================================
// ================              Sales Order              ==================


// =========================================================================
// =========================================================================
// =========  START  so_warehouse_filter_from_branch_permissions ==============



frappe.ui.form.on('Sales Order', {

    branch_link_app_additional_settings_to_config: function(frm) {
        frm.set_value('data_set_warehouse_form_app_additional_settings_to_config', '');

        apply_warehouse_filter(frm);
    },

    refresh: function(frm) {
        apply_warehouse_filter(frm);
    },

    onload: function(frm) {
        apply_warehouse_filter(frm);
    }
});

function apply_warehouse_filter(frm) {
    let branch_name = frm.doc.branch_link_app_additional_settings_to_config;

    if (branch_name) {
        frappe.db.exists('Warehouse Permissions for Branch-Linked Warehouses', branch_name)
            .then(exists => {
                if (exists) {
                    frappe.call({
                        method: 'frappe.client.get',
                        args: {
                            doctype: 'Warehouse Permissions for Branch-Linked Warehouses',
                            name: branch_name
                        },
                        callback: function(r) {
                            if (r.message) {
                                let warehouses = r.message.warehouse_link_table_data || [];
                                let warehouse_list = warehouses.map(w => w.warehouse_link_with_table_data_a_01);

                                if (warehouse_list.length > 0) {
                                    frm.set_query('data_set_warehouse_form_app_additional_settings_to_config', () => {
                                        return {
                                            filters: {
                                                'name': ['in', warehouse_list]
                                            }
                                        };
                                    });
                                }

                                frm.refresh_field('data_set_warehouse_form_app_additional_settings_to_config');
                            }
                        }
                    });
                } else {
                    frappe.show_alert({
                        message: `<b>${__('لم يتم العثور على')}</b><br>
                                 ${branch_name}<br>
                                 <small>${__('غير موجود في صلاحيات المستودعات للفروع')}</small>`,
                        indicator: 'red'
                    }, 7);

                    frm.set_value('branch_link_app_additional_settings_to_config', '');
                    frm.set_value('data_set_warehouse_form_app_additional_settings_to_config', '');
                }
            });
    } else {
        frm.set_query('data_set_warehouse_form_app_additional_settings_to_config', () => {
            return {};
        });
        frm.refresh_field('data_set_warehouse_form_app_additional_settings_to_config');
    }
}





// =========  END so_warehouse_filter_from_branch_permissions ==============
// =========================================================================
// =========================================================================




// =========================================================================
// =========================================================================
// =========  START Restrict Warehouse Editing Based on Settings  (SO) ==============



frappe.ui.form.on('Sales Order', {

    refresh: function(frm) {
        apply_warehouse_readonly(frm);
    },

    onload: function(frm) {
        apply_warehouse_readonly(frm);
    },


    // ✅ Sync Warehouse Selection on Validate
    validate: function(frm) {
        let selected_warehouse = frm.doc.data_set_warehouse_form_app_additional_settings_to_config;

        if (selected_warehouse) {
            frm.set_value('set_warehouse', selected_warehouse);

            if (frm.doc.items && frm.doc.items.length > 0) {
                frm.doc.items.forEach(function(row) {
                    row.warehouse = selected_warehouse;
                });
            }

            frm.refresh_field('set_warehouse');
            frm.refresh_field('items');
        }
    }

});

function apply_warehouse_readonly(frm) {
    frappe.call({
        method: 'additional_settings_to_config_test_001.additional_settings_to_config_test_001.warehouse_permissions_for_branch_linked_warehouses.get_warehouse_settings_so',
        callback: function(r) {
            if (r.message && r.message.success) {
                let prevent_edit = r.message.prevent_warehouse_edit;

                if (prevent_edit) {
                    frm.set_df_property('set_warehouse', 'read_only', 1);

                    frm.fields_dict.items.grid.update_docfield_property(
                        'warehouse',
                        'read_only',
                        1
                    );

                    frappe.show_alert({
                        message: __('تعديل المستودع معطّل من الإعدادات'),
                        indicator: 'orange'
                    }, 3);

                } else {
                    frm.set_df_property('set_warehouse', 'read_only', 0);

                    frm.fields_dict.items.grid.update_docfield_property(
                        'warehouse',
                        'read_only',
                        0
                    );
                }

                frm.refresh_field('set_warehouse');
                frm.refresh_field('items');
            }
        },
        error: function(r) {
            console.error('Error fetching warehouse settings:', r);
        }
    });
}



// =========  END Restrict Warehouse Editing Based on Settings  (SO) ==============
// =========================================================================
// =========================================================================





// ================              Sales Order              ==================
// =========================================================================






// =========================================================================
// ================              Delivery Note              ==================


// =========================================================================
// =========================================================================
// =========  START  dn_warehouse_filter_from_branch_permissions ==============



frappe.ui.form.on('Delivery Note', {

    branch_link_app_additional_settings_to_config: function(frm) {
        frm.set_value('data_set_warehouse_form_app_additional_settings_to_config', '');

        apply_warehouse_filter(frm);
    },

    refresh: function(frm) {
        apply_warehouse_filter(frm);
    },

    onload: function(frm) {
        apply_warehouse_filter(frm);
    }
});

function apply_warehouse_filter(frm) {
    let branch_name = frm.doc.branch_link_app_additional_settings_to_config;

    if (branch_name) {
        frappe.db.exists('Warehouse Permissions for Branch-Linked Warehouses', branch_name)
            .then(exists => {
                if (exists) {
                    frappe.call({
                        method: 'frappe.client.get',
                        args: {
                            doctype: 'Warehouse Permissions for Branch-Linked Warehouses',
                            name: branch_name
                        },
                        callback: function(r) {
                            if (r.message) {
                                let warehouses = r.message.warehouse_link_table_data || [];
                                let warehouse_list = warehouses.map(w => w.warehouse_link_with_table_data_a_01);

                                if (warehouse_list.length > 0) {
                                    frm.set_query('data_set_warehouse_form_app_additional_settings_to_config', () => {
                                        return {
                                            filters: {
                                                'name': ['in', warehouse_list]
                                            }
                                        };
                                    });
                                }

                                frm.refresh_field('data_set_warehouse_form_app_additional_settings_to_config');
                            }
                        }
                    });
                } else {
                    frappe.show_alert({
                        message: `<b>${__('لم يتم العثور على')}</b><br>
                                 ${branch_name}<br>
                                 <small>${__('غير موجود في صلاحيات المستودعات للفروع')}</small>`,
                        indicator: 'red'
                    }, 7);

                    frm.set_value('branch_link_app_additional_settings_to_config', '');
                    frm.set_value('data_set_warehouse_form_app_additional_settings_to_config', '');
                }
            });
    } else {
        frm.set_query('data_set_warehouse_form_app_additional_settings_to_config', () => {
            return {};
        });
        frm.refresh_field('data_set_warehouse_form_app_additional_settings_to_config');
    }
}





// =========  END dn_warehouse_filter_from_branch_permissions ==============
// =========================================================================
// =========================================================================




// =========================================================================
// =========================================================================
// =========  START Restrict Warehouse Editing Based on Settings  (DN) ==============



frappe.ui.form.on('Delivery Note', {

    refresh: function(frm) {
        apply_warehouse_readonly(frm);
    },

    onload: function(frm) {
        apply_warehouse_readonly(frm);
    },


    // ✅ Sync Warehouse Selection on Validate
    validate: function(frm) {
        let selected_warehouse = frm.doc.data_set_warehouse_form_app_additional_settings_to_config;

        if (selected_warehouse) {
            frm.set_value('set_warehouse', selected_warehouse);

            if (frm.doc.items && frm.doc.items.length > 0) {
                frm.doc.items.forEach(function(row) {
                    row.warehouse = selected_warehouse;
                });
            }

            frm.refresh_field('set_warehouse');
            frm.refresh_field('items');
        }
    }

});

function apply_warehouse_readonly(frm) {
    frappe.call({
        method: 'additional_settings_to_config_test_001.additional_settings_to_config_test_001.warehouse_permissions_for_branch_linked_warehouses.get_warehouse_settings_dn',
        callback: function(r) {
            if (r.message && r.message.success) {
                let prevent_edit = r.message.prevent_warehouse_edit;

                if (prevent_edit) {
                    frm.set_df_property('set_warehouse', 'read_only', 1);

                    frm.fields_dict.items.grid.update_docfield_property(
                        'warehouse',
                        'read_only',
                        1
                    );

                    frappe.show_alert({
                        message: __('تعديل المستودع معطّل من الإعدادات'),
                        indicator: 'orange'
                    }, 3);

                } else {
                    frm.set_df_property('set_warehouse', 'read_only', 0);

                    frm.fields_dict.items.grid.update_docfield_property(
                        'warehouse',
                        'read_only',
                        0
                    );
                }

                frm.refresh_field('set_warehouse');
                frm.refresh_field('items');
            }
        },
        error: function(r) {
            console.error('Error fetching warehouse settings:', r);
        }
    });
}



// =========  END Restrict Warehouse Editing Based on Settings  (DN) ==============
// =========================================================================
// =========================================================================





// ================              Delivery Note              ==================
// =========================================================================













// -------------------------------------------------------------------------
// -------------------------------------------------------------------------




// =========================================================================
// =========================================================================
// =========  START  ==============






// =========  END  ==============
// =========================================================================
// =========================================================================






// -------------------------------------------------------------------------
// -------------------------------------------------------------------------


// -------------------------------------------------------------------------
// -------------------------------------------------------------------------


