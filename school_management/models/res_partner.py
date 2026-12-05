# -*- coding: utf-8 -*-
from odoo import api, fields, models


class Partner(models.Model):
    _inherit = 'res.partner'

    birthdate = fields.Date(string="Birthdate")

    # Odoo 19 creates records in batches, so create() receives a list of dicts
    # (the lab's version with a single `vals` dict is the pre-Odoo-17 style).
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            # Automatically set a default birthdate when creating a partner
            if not vals.get('birthdate'):
                vals['birthdate'] = '1996-01-01'  # Default birthdate
        return super().create(vals_list)
