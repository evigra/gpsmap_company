import datetime
import requests
import random
from dateutil.relativedelta import relativedelta
from odoo import http, api, fields, models, _
from odoo.http import request
from odoo.exceptions import ValidationError

class res_partner(models.Model):
    _inherit = "res.partner"

    customer_id = fields.Many2one(
        'res.partner',
        string='Company',
        default=lambda self: self.env.user.company_active_id.id,
        domain=lambda self: [
            ('id', 'in', self.env.user.customer_ids.ids)
        ]
    )