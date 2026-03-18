from odoo import fields, models, api
from odoo.exceptions import UserError

import datetime, pytz, json, logging, warnings
_logger = logging.getLogger(__name__)


class fleet_vehicle_assignation_log(models.Model):
    _inherit = "fleet.vehicle.assignation.log"

    customer_id = fields.Many2one(
        'res.partner',
        string='Company',
        default=lambda self: self.env.user.company_active_id.id,
        domain=lambda self: [
            ('id', 'in', self.env.user.customer_ids.ids)
        ]
    )