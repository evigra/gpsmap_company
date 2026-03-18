from odoo import models
from odoo.http import request


class IrHttp(models.AbstractModel):
    _inherit = 'ir.http'

    def session_info(self):
        result = super().session_info()

        user = request.env.user

        result['company_active_name'] = (
            user.company_active_id.name
            if user.company_active_id
            else False
        )

        return result