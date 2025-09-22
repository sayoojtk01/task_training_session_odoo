# -*- coding: utf-8 -*-

{
    "name": "Stundent Training Sessions",
    "version": "1.0",
    "summary": " Students Training Sessions",
    "description": """ Students Training sessions 
                   and attendances mark """,
    "category": "Education",
    "author": "Sayooj tk",
    "depends": ['base','contacts' ],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "views/res_partner_inherit.xml",
        "views/training_session_views.xml",
        "views/students_attandance.xml",
        "reports/training_session_report.xml",
        "views/menu.xml",
    ],
    'images': [
        'static/description/home.png',
    ],
    "installable": True,
    "application": False,
}