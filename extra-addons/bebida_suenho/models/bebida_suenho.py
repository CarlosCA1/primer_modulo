# -*- coding: utf-8 -*-
from odoo import models, fields, api

class BebidaSuenho(models.Model):
    _name = 'bebida.suenho'
    _description = 'Recomendación de bebida según sueño'

    alumno = fields.Char(string="Nombre del alumno")
    nivel_suenho = fields.Integer(string="Nivel de sueño (1-10)")
    bebida_recomendada = fields.Char(
        string="Bebida recomendada",
        compute="_compute_bebida",
        store=True
    )

    @api.depends('nivel_suenho')
    def _compute_bebida(self):
        for record in self:
            if 1 <= record.nivel_suenho <= 3:
                record.bebida_recomendada = "Café con leche"
            elif 4 <= record.nivel_suenho <= 6:
                record.bebida_recomendada = "Café solo largo"
            elif 7 <= record.nivel_suenho <= 9:
                record.bebida_recomendada = "Café solo larguísimo"
            elif record.nivel_suenho == 10:
                record.bebida_recomendada = "Inyección de adrenalina"
            else:
                record.bebida_recomendada = "Nivel inválido"
