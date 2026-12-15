{
    "name": "{{title}}",
    "summary": "{{description}}",
    "version": "{{odoo_series}}.1.0.0",
    "author": "{{author}}",
    "category": "Uncategorized",
    "license": "LGPL-3",
    "depends": ["base"],
    "data": [
        "security/{{name}}_security.xml",
        "security/ir.model.access.csv",
    ],
    "installable": True,
    "application": False,
}
