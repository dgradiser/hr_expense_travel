from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    hide_from_list = fields.Boolean(
        string="Hide from List View",
        default=False,
        copy=False,
        help="When checked, this order will not appear in the main "
             "Quotations and Sales Orders list views.",
    )