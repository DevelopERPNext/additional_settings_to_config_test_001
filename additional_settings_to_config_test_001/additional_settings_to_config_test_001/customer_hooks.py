
# additional_settings_to_config_test_001/customer_hooks.py


import re
import frappe
from frappe import _




def _normalize_number(val: str) -> str:
    return (val or "").strip().replace(" ", "").replace("-", "")

def _validate_ksa_vat(tax_id: str):
    v = _normalize_number(tax_id)

    if not re.fullmatch(r"\d{15}", v):
        frappe.throw(_("الرقم الضريبي يجب أن يكون 15 رقمًا (أرقام فقط)."))

    if not v.startswith("3"):
        frappe.throw(_("الرقم الضريبي (VAT) في السعودية يجب أن يبدأ بالرقم 3."))

    return v

def _validate_cr(cr: str):
    v = _normalize_number(cr)

    if not re.fullmatch(r"\d{10}", v):
        frappe.throw(_("رقم السجل التجاري يجب أن يكون 10 أرقام (بدون حروف)."))

    return v




def _normalize_phone(val: str) -> str:
    """
    Normalize phone input:
    - remove spaces, dots
    """
    v = (val or "").strip()
    v = re.sub(r"[\s\-\(\)\.]+", "", v)
    return v


def _validate_phone_any(mobile_no: str, field_label: str = "رقم الهاتف") -> str:
    """
    Generic phone validation (any country):
    - allow optional leading +
    - after removing separators, only digits are allowed
    - length (digits only) between 7 and 15
    - returns normalized value (keeps leading + if provided)
    """
    v = _normalize_phone(mobile_no)

    if not v:
        return ""

    if v.count("+") > 1 or ("+" in v and not v.startswith("+")):
        frappe.throw(_(f"{field_label} غير صحيح: علامة + يجب أن تكون في البداية فقط."))

    digits = v[1:] if v.startswith("+") else v

    if not re.fullmatch(r"\d+", digits):
        frappe.throw(_(f"{field_label} غير صحيح: يجب أن يحتوي على أرقام فقط (مع السماح بـ + في البداية)."))

    if not (7 <= len(digits) <= 15):
        frappe.throw(_(f"{field_label} غير صحيح: طول الرقم يجب أن يكون بين 7 و 15 رقم."))

    return ("+" + digits) if v.startswith("+") else digits





def validate_customer(doc, method=None):
    is_company = (doc.customer_type == "Company")

    missing = []
    if is_company and not doc.get("tax_id"):
        missing.append(_("الرقم الضريبي"))
    if is_company and not doc.get("c_r_n_o_a_003_asc"):
        missing.append(_("رقم السجل التجاري"))

    if missing:
        frappe.throw(_("Missing required fields for Company: ") + ", ".join(missing))

    if is_company and doc.get("tax_id"):
        # vat = _validate_ksa_vat(doc.tax_id)

        vat = doc.tax_id

        doc.tax_id = vat
        doc.custom_vat_registration_number = vat

    if is_company and doc.get("c_r_n_o_a_003_asc"):
        # cr = _validate_cr(doc.c_r_n_o_a_003_asc)

        cr = doc.c_r_n_o_a_003_asc

        doc.c_r_n_o_a_003_asc = cr
        doc.c_r_n_o_a_001 = cr
        doc.c_r_n_o_a_002 = cr

    if doc.get("mobile_no"):
        doc.mobile_no = _validate_phone_any(doc.mobile_no, field_label="رقم الجوال")

    if not is_company:
        if doc.get("tax_id"):
            doc.tax_id = ""
        if doc.get("c_r_n_o_a_003_asc"):
            doc.c_r_n_o_a_003_asc = ""





