{
    'name': 'Foxtrot Purchase',
    'version': '1.0.0',
    'category': 'Inventory/Purchase',
    'summary': 'Purchase order PDF: show expected arrival per line, drop discount and taxes columns',
    'author': 'ArcheTI',
    'website': 'https://archeti.com',
    'license': 'LGPL-3',
    'depends': ['purchase'],
    'data': [
        'report/purchase_order_templates.xml',
    ],
    'installable': True,
    'application': False,
}
