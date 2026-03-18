from odoo import fields, models, api
from odoo.exceptions import UserError

import datetime, pytz, json, logging, warnings
_logger = logging.getLogger(__name__)


class vehicle(models.Model):
    _inherit = "fleet.vehicle"

    customer_id = fields.Many2one(
        'res.partner',
        string='Related Company',
        default=lambda self: self.env.user.company_active_id.id,
        domain=lambda self: [
            ('id', 'in', self.env.user.customer_ids.ids)
        ]
    )
