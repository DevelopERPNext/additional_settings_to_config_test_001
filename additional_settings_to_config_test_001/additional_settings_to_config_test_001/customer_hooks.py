

# additional_settings_to_config_test_001/customer_hooks.py

import frappe
from frappe import _

def validate_customer(doc, method=None):
    is_company = (doc.customer_type == "Company")

    missing = []
    if is_company and not doc.get("tax_id"):
        missing.append(_("الرقم الضريبي"))
    if is_company and not doc.get("c_r_n_o_a_003_asc"):
        missing.append(_("رقم السجل التجاري"))

    if missing:
        frappe.throw(_("Missing required fields for Company: ") + ", ".join(missing))

    if doc.get("tax_id"):
        doc.custom_vat_registration_number = doc.tax_id

    if doc.get("c_r_n_o_a_003_asc"):
        doc.c_r_n_o_a_001 = doc.c_r_n_o_a_003_asc
        doc.c_r_n_o_a_002 = doc.c_r_n_o_a_003_asc

    if not is_company:
        if doc.get("tax_id"):
            doc.tax_id = ""
        if doc.get("c_r_n_o_a_003_asc"):
            doc.c_r_n_o_a_003_asc = ""
