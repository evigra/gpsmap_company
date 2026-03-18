import datetime
import requests
import random
from dateutil.relativedelta import relativedelta
from odoo import http, api, fields, models, _
from odoo.http import request
from odoo.exceptions import ValidationError

class res_users(models.Model):
    _inherit = "res.users"

    customer_ids = fields.Many2many(
        'res.partner',
        'res_partner_related_rel',  # tabla relacional
        'partner_id',               # columna origen
        'related_partner_id',       # columna destino
        string='Empresas Relacionadas'
    )
    company_active_id = fields.Many2one(
        'res.partner',
        required=True,
        domain="[('id', 'in', customer_ids)]",
        string='Company Active'    
    )

    
    def write(self, vals):
        res = super().write(vals)

        # Si cambió la relación de partners, limpiar cachés de seguridad
        if 'customer_ids' in vals:
            self.env['ir.rule'].clear_caches()
            self.env['ir.model.access'].clear_caches()

        return res    


    @api.constrains('company_active_id', 'customer_ids')
    def _check_company_active_id(self):
        for record in self:
            if record.company_active_id and record.company_active_id not in record.customer_ids:
                raise ValidationError(
                    'The active company must belong to the Related Companies.'
                )