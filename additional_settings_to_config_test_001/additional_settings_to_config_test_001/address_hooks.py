import frappe
from frappe.model.naming import make_autoname

def autoname_address(doc, method=None):
    address_type = (doc.get("address_type") or "Address").strip()
    address_type = address_type.replace(" ", "-")
    doc.name = make_autoname(f"{address_type}-.#####")


