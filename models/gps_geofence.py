from odoo import api, fields, models     
from odoo.exceptions import ValidationError
from odoo.exceptions import AccessError

import hashlib, datetime, pytz


class gps_geofence(models.Model):
    _inherit = "gps_geofence"

    all = fields.Boolean('All Customer')
    customer_id = fields.Many2one(
        'res.partner',
        string='Company',
        default=lambda self: self.env.user.company_active_id.id,
        domain=lambda self: [
            ('id', 'in', self.env.user.customer_ids.ids)
        ]
    )


    def write(self, vals):
        # Permitir modificaciones a administradores
        if not self.env.user.has_group('base.group_system'):
            if self.filtered(lambda r: r.all):
                raise AccessError(
                    'You cannot modify a global geofence.'
                )

        return super().write(vals)

    def unlink(self):
        # Permitir eliminaciones a administradores
        if not self.env.user.has_group('base.group_system'):
            if self.filtered(lambda r: r.all):
                raise AccessError(
                    'You cannot delete a global geofence.'
                )

        return super().unlink()
