import frappe
from frappe import _




# ==================================================================
# ==================================================================
# ========== START START Restrict Warehouse Editing Based on Settings  (SO) ==================



@frappe.whitelist()
def get_warehouse_settings_so():
    """
     Single DocType
    """
    try:
        settings = frappe.get_single('additional_settings_to_config_DC_01')

        return {
            'success': True,
            'prevent_warehouse_edit': settings.get('so_prevent_manual_warehouse_edit_if_enabled', 0),
        }
    except Exception as e:
        frappe.log_error(f"Error getting warehouse settings: {str(e)}")
        return {
            'success': False,
            'prevent_warehouse_edit': 0,
            'error': str(e)
        }



# ========== END START Restrict Warehouse Editing Based on Settings  (SO) ==================
# ==================================================================
# ==================================================================





# ==================================================================
# ==================================================================
# ========== START START Restrict Warehouse Editing Based on Settings  (DN) ==================



@frappe.whitelist()
def get_warehouse_settings_dn():
    """
     Single DocType
    """
    try:
        settings = frappe.get_single('additional_settings_to_config_DC_01')

        return {
            'success': True,
            'prevent_warehouse_edit': settings.get('dn_prevent_manual_warehouse_edit_if_enabled', 0),
        }
    except Exception as e:
        frappe.log_error(f"Error getting warehouse settings: {str(e)}")
        return {
            'success': False,
            'prevent_warehouse_edit': 0,
            'error': str(e)
        }



# ========== END START Restrict Warehouse Editing Based on Settings  (DN) ==================
# ==================================================================
# ==================================================================


