from odoo import api, fields, models     
import hashlib, datetime, pytz

class gps_mirror(models.Model):
    _inherit = "gps_mirror"

    customer_id = fields.Many2one(
        'res.partner',
        string='Company',
        default=lambda self: self.env.user.company_active_id.id,
        domain=lambda self: [
            ('id', 'in', self.env.user.customer_ids.ids)
        ]
    )
