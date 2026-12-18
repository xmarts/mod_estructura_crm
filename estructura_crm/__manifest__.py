# -*- coding: utf-8 -*-
{
    'name': "estructura_crm",
    'summary': """
        Add-ons module for the crm module""",
    'description': """
        Add-ons module for the crm module (19.0-neutralized: campos almacenados y vistas mínimas).
    """,
    'author': "Xmarts",
    'collaborators': "Gilberto Santiago Acevedo",
    'website': "https://www.xmarts.com",
    'category': 'Sales/CRM',
    'version': '19.0.1.0.0',
    'license': 'LGPL-3',
    'depends': ['base', 'crm', 'contacts', 'mail'],
    'data': [
        'views/views.xml',
    ],
}
