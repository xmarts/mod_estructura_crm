# -*- coding: utf-8 -*-

from odoo import models, fields


class CrmLead(models.Model):
    _inherit = "crm.lead"

    date_now = fields.Datetime(string="Fecha de lead")
    # 19.0-neutralized: `mobile` desaparece del estándar en Odoo 19 (crm.lead y res.partner).
    # Se declara como campo simple en el módulo para conservar/alojar el dato si el cliente
    # decide mantener un segundo número (respaldado pre-upgrade desde v15).
    mobile = fields.Char(string="Móvil", tracking=True)

    # 19.0-neutralized: elementos omitidos hasta decisión final del cliente en rama 19.0:
    # - `partner_address_mobile`: related a `partner_id.mobile`, inexistente en 19 (0 datos).
    # - Redefinición de `phone`: `track_visibility` obsoleto; ya está en el estándar 19.
    # - Redefinición de `res.partner.company_type`: solo cambiaba etiquetas (cubrible por traducción).
