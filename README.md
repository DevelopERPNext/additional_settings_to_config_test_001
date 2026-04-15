# Additional Settings To Config Test 001

Custom App for Frappe / ERPNext  إعدادات وتحسينات مخصصة على بعض الـ Doctypes (Customer / Stock Entry / Address / Sales Invoice) عن طريق:
- **hooks.py** (doc_events / doctype_js / doctype_list_js)
- **Client Scripts (JS)**
- **Server-side Validations (Python)**
- **Fixtures (Custom Fields)**

---

## App Info

- **App Name:** additional_settings_to_config_test_001  
- **Title:** Additional Settings To Config Test 001  
- **Publisher:** khattab.info  
- **License:** MIT  

---

## Features

### 1) Sales Invoice: رسالة عند التحقق (Validate)
عند حفظ/Validate **Sales Invoice** يتم عرض رسالة:

- الملف:
  - `additional_settings_to_config_test_001/additional_settings_to_config.py`
- Hook:
  - `doc_events["Sales Invoice"]["validate"] -> create_print_msg`

> الرسالة: `Additional Settings To Config Test 001 has been created.`

---

### 2) Customer: Required Fields حسب نوع العميل + نسخ تلقائي للحقول

#### A) Required Fields فقط عندما يكون Customer Type = Company
عند اختيار **Company** يتم جعل الحقول التالية Required:
- `tax_id`
- `c_r_n_o_a_003_asc` (حقل جديد)

وعند عدم كون العميل Company:
- يتم إلغاء الـ Required
- ويتم مسح القيم من الحقول (حسب منطق التطبيق)

#### B) Auto Copy Fields
عند إدخال `tax_id` يتم نسخه إلى:
- `custom_vat_registration_number`

وعند إدخال `c_r_n_o_a_003_asc` يتم نسخه إلى:
- `c_r_n_o_a_001`
- `c_r_n_o_a_002`

#### Client Script (JS)
- الملف:
  - `public/js/customer.js`
- تم ربطه في hooks:
  - `doctype_js["Customer"] = "public/js/customer.js"`

#### Server-side Validation (Python)
- الملف:
  - `additional_settings_to_config_test_001/customer_hooks.py`
- تم ربطه في hooks:
  - `doc_events["Customer"]["validate"] -> validate_customer`

> ملاحظة: الـ Server validation يضمن التنفيذ حتى مع Import/API أو تعطيل JS.

---

### 3) Stock Entry: حقل تأكيد استلام يظهر فقط لمعاملات Material Transfer

تم إضافة حقل جديد داخل **Stock Entry**:

- **Fieldname:** `confirm_receipt_by_receiver`
- **Type:** Check
- **Label:** تأكيد إستلام من طرف الجانب المستلم البضاعة
- يظهر فقط إذا:
  - `purpose == "Material Transfer"` أو `stock_entry_type == "Material Transfer"`
- يظهر في List View:
  - `in_list_view = 1`
- يمكن تعديله بعد Submit:
  - `allow_on_submit = 1`

---

### 4) Address: Naming Series حسب Address Type
تم تخصيص تسمية مستند **Address** لتكون بالشكل:

`{address_type}-.#####`

مثال:
- `Billing-00001`
- `Shipping-00002`

- الملف:
  - `additional_settings_to_config_test_001/address_hooks.py`
- Hook:
  - `doc_events["Address"]["autoname"] -> autoname_address`

---

## Fixtures (Custom Fields)

الملف:
- `fixtures/custom_field.json`

يحتوي حالياً على:
1) `ToDo` : `to_do_test_a_001` (Select)
2) `Customer` : `c_r_n_o_a_003_asc` (Data)
   - مفعّل في Quick Entry:
     - `allow_in_quick_entry = 1`
3) `Stock Entry` : `confirm_receipt_by_receiver` (Check)
   - يظهر فقط لـ Material Transfer
   - يظهر في List View
   - يسمح بالتعديل بعد Submit

---

## hooks.py Summary

- `doc_events`
  - Sales Invoice -> validate -> create_print_msg
  - Customer -> validate -> validate_customer
  - Address -> autoname -> autoname_address

- `doctype_js`
  - Sales Invoice / Sales Order / Delivery Note / Stock Entry -> `public/js/additional_settings_to_config.js`
  - Customer -> `public/js/customer.js`

- `doctype_list_js`
  - Sales Invoice / Stock Entry -> `public/js/additional_settings_to_config.js`

- `fixtures`
  - Custom Field fixtures for module: "Additional Settings To Config Test 001"

---

## Installation / Update

بعد أي تعديل (JS/Python/Fixtures) شغّل:

```bash
cd /home/khattab/frappe-bench
bench --site YOUR_SITE_NAME migrate
bench --site YOUR_SITE_NAME clear-cache
bench build --app additional_settings_to_config_test_001
bench restart
