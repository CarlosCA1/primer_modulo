# -*- coding: utf-8 -*-
{
    'name': "bebida_suenho",
    'summary': "Recomienda bebida_suenho según nivel de sueño",
    'description': """
Módulo sencillo para recomendar bebidas a alumnos en función de su nivel de sueño.
""",
    'author': "Daniel Castelao",
    'website': "https://www.danielcastelao.org",
    'category': 'Education',
    'version': '0.1',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/bebida_views.xml',
    ],
    'installable': True,
    'application': True,
}
