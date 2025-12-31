// additional_settings_to_config_test_001/public/js/customer.js

frappe.ui.form.on("Customer", {
  onload(frm) {
    frm.trigger("toggle_company_required_fields");
  },

  refresh(frm) {
    frm.trigger("toggle_company_required_fields");
  },

  customer_type(frm) {
    frm.trigger("toggle_company_required_fields");
  },

  tax_id(frm) {
    if (frm.doc.tax_id) {
      frm.set_value("custom_vat_registration_number", frm.doc.tax_id);
    }
  },

  c_r_n_o_a_003_asc(frm) {
    if (frm.doc.c_r_n_o_a_003_asc) {
      frm.set_value("c_r_n_o_a_001", frm.doc.c_r_n_o_a_003_asc);
      frm.set_value("c_r_n_o_a_002", frm.doc.c_r_n_o_a_003_asc);
    }
  },

  validate(frm) {
    frm.trigger("toggle_company_required_fields");

    if (frm.doc.tax_id) {
      frm.doc.custom_vat_registration_number = frm.doc.tax_id;
    }
    if (frm.doc.c_r_n_o_a_003_asc) {
      frm.doc.c_r_n_o_a_001 = frm.doc.c_r_n_o_a_003_asc;
    }
  },

  toggle_company_required_fields(frm) {
    const is_company = frm.doc.customer_type === "Company";

    frm.toggle_reqd("tax_id", is_company);
    frm.toggle_reqd("c_r_n_o_a_003_asc", is_company);

    if (frm.fields_dict.tax_id) {
      frm.fields_dict.tax_id.df.reqd = is_company ? 1 : 0;
      frm.refresh_field("tax_id");
    }

    if (frm.fields_dict.c_r_n_o_a_002) {
      frm.fields_dict.c_r_n_o_a_003_asc.df.reqd = is_company ? 1 : 0;
      frm.refresh_field("c_r_n_o_a_003_asc");
    }

    if (!is_company && frm.doc.tax_id) {
      frm.set_value("tax_id", "");
    }
    if (!is_company && frm.doc.c_r_n_o_a_003_asc) {
      frm.set_value("c_r_n_o_a_003_asc", "");
    }
  },
});





