app_name = "additional_settings_to_config_test_001"
app_title = "Additional Settings To Config Test 001"
app_publisher = "khattab.info"
app_description = "bench new-app additional_settings_to_config_test_001"
app_email = "khattab@info.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "additional_settings_to_config_test_001",
# 		"logo": "/assets/additional_settings_to_config_test_001/logo.png",
# 		"title": "Additional Settings To Config Test 001",
# 		"route": "/additional_settings_to_config_test_001",
# 		"has_permission": "additional_settings_to_config_test_001.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/additional_settings_to_config_test_001/css/additional_settings_to_config_test_001.css"
# app_include_js = "/assets/additional_settings_to_config_test_001/js/additional_settings_to_config_test_001.js"

# include js, css files in header of web template
# web_include_css = "/assets/additional_settings_to_config_test_001/css/additional_settings_to_config_test_001.css"
# web_include_js = "/assets/additional_settings_to_config_test_001/js/additional_settings_to_config_test_001.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "additional_settings_to_config_test_001/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "additional_settings_to_config_test_001/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "additional_settings_to_config_test_001.utils.jinja_methods",
# 	"filters": "additional_settings_to_config_test_001.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "additional_settings_to_config_test_001.install.before_install"
# after_install = "additional_settings_to_config_test_001.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "additional_settings_to_config_test_001.uninstall.before_uninstall"
# after_uninstall = "additional_settings_to_config_test_001.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "additional_settings_to_config_test_001.utils.before_app_install"
# after_app_install = "additional_settings_to_config_test_001.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "additional_settings_to_config_test_001.utils.before_app_uninstall"
# after_app_uninstall = "additional_settings_to_config_test_001.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "additional_settings_to_config_test_001.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"additional_settings_to_config_test_001.tasks.all"
# 	],
# 	"daily": [
# 		"additional_settings_to_config_test_001.tasks.daily"
# 	],
# 	"hourly": [
# 		"additional_settings_to_config_test_001.tasks.hourly"
# 	],
# 	"weekly": [
# 		"additional_settings_to_config_test_001.tasks.weekly"
# 	],
# 	"monthly": [
# 		"additional_settings_to_config_test_001.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "additional_settings_to_config_test_001.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "additional_settings_to_config_test_001.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "additional_settings_to_config_test_001.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["additional_settings_to_config_test_001.utils.before_request"]
# after_request = ["additional_settings_to_config_test_001.utils.after_request"]

# Job Events
# ----------
# before_job = ["additional_settings_to_config_test_001.utils.before_job"]
# after_job = ["additional_settings_to_config_test_001.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"additional_settings_to_config_test_001.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }









# ================================  Adding =====================================


# Additional Settings To Config Test 001

# additional_settings_to_config_test_001


# app_include_css = "/assets/additional_settings_to_config_test_001/css/font_style.css"


# override_doctype_class = {
#     "Work Order": "additional_settings_to_config_test_001.overrides.work_order.CustomWorkOrder",
# }


doc_events = {
    "Sales Invoice": {
        "validate": [
            "additional_settings_to_config_test_001.additional_settings_to_config_test_001.additional_settings_to_config.create_print_msg",
        ],
        # "on_submit": [
        #     # "additional_settings_to_config_test_001.additional_settings_to_config_test_001.additional_settings_to_config.create_print_msg",
        # ],
        # "before_insert": [
        #     "additional_settings_to_config_test_001.additional_settings_to_config_test_001.additional_settings_to_config.auto_assign_naming_series_for_sales_invoices",
        # ],
        # # "before_save": [
        # #     "additional_settings_to_config_test_001.additional_settings_to_config_test_001.additional_settings_to_config.auto_assign_naming_series_for_sales_invoices",
        # # ],
    },
}


doctype_js = {
    "Sales Invoice": [
        "public/js/additional_settings_to_config.js",
        "public/js/warehouse_permissions_for_branch_linked_warehouses.js"
    ],
    "Sales Order": [
        "public/js/additional_settings_to_config.js",
        "public/js/warehouse_permissions_for_branch_linked_warehouses.js"
    ],
    "Delivery Note": [
        "public/js/additional_settings_to_config.js",
        "public/js/warehouse_permissions_for_branch_linked_warehouses.js"
    ],
    "Stock Entry": [
        "public/js/additional_settings_to_config.js",
        "public/js/warehouse_permissions_for_branch_linked_warehouses.js"
    ],
}


doctype_list_js = {
    "Sales Invoice": "public/js/additional_settings_to_config.js",
    "Stock Entry": "public/js/additional_settings_to_config.js",
}

fixtures = [{"dt": "Custom Field", "filters": [["module", "=", "Additional Settings To Config Test 001"]]}]


# ---------------------------------


doctype_js.update({
    "Customer": "public/js/customer.js",
})


doc_events.update({
    "Customer": {
        "validate": [
            "additional_settings_to_config_test_001.additional_settings_to_config_test_001.customer_hooks.validate_customer",
        ],
    },
})


doc_events.update({
    "Address": {
        "autoname": [
            "additional_settings_to_config_test_001.additional_settings_to_config_test_001.address_hooks.autoname_address",
        ],
    }
})




