from odoo import models, fields, api
from odoo.exceptions import ValidationError


class HrExpense(models.Model):
    _inherit = 'hr.expense'

    is_travel_expense = fields.Boolean(
        string='Travel Expense',
        default=False,
        help='Check this box if this expense is a travel (mileage / trip) expense. '
             'Additional travel fields will become available.',
    )

    # --- Travel timing -------------------------------------------------
    departure_date = fields.Datetime(
        string='Departure Date & Time',
        help='Date and time the trip started.',
    )
    arrival_date = fields.Datetime(
        string='Arrival Date & Time',
        help='Date and time the trip ended.',
    )

    # --- Travel route ----------------------------------------------------
    travel_from = fields.Char(
        string='From',
        help='Place of departure (place A).',
    )
    travel_to = fields.Char(
        string='To',
        help='Place of arrival (place B).',
    )
    travel_reason = fields.Text(
        string='Travel Reason',
        help='Reason / purpose of the trip.',
    )

    # --- Travel cost calculation ----------------------------------------
    distance_km = fields.Float(
        string='Distance (km)',
        digits=(16, 2),
        help='Distance travelled, in kilometers.',
    )
    price_per_km = fields.Float(
        string='Price per km',
        digits=(16, 4),
        help='Reimbursement rate per kilometer.',
    )
    travel_total_amount = fields.Monetary(
        string='Travel Amount',
        compute='_compute_travel_total_amount',
        store=True,
        currency_field='currency_id',
        help='Distance (km) x Price per km.',
    )

    @api.depends('distance_km', 'price_per_km')
    def _compute_travel_total_amount(self):
        for expense in self:
            expense.travel_total_amount = expense.distance_km * expense.price_per_km

    @api.onchange('product_id')
    def _onchange_expense_product_id(self):
        for expense in self:
            if expense.product_id and expense.product_id.default_code == 'TRANS & ACC':
                expense.is_travel_expense = True
            else:
                expense.is_travel_expense = False

    @api.onchange('is_travel_expense', 'distance_km', 'price_per_km')
    def _onchange_travel_amount(self):
        """Reflect the calculated travel amount on the expense's
        unit price / quantity so that the standard total_amount
        used for reporting and reimbursement stays in sync."""
        for expense in self:
            if expense.is_travel_expense:
                expense.quantity = 1.0
                expense.total_amount = expense.distance_km * expense.price_per_km

    @api.constrains('departure_date', 'arrival_date')
    def _check_travel_dates(self):
        for expense in self:
            if expense.departure_date and expense.arrival_date \
                    and expense.arrival_date < expense.departure_date:
                raise ValidationError(
                    'The arrival date/time cannot be earlier than the departure date/time.'
                )

    @api.constrains('distance_km', 'price_per_km')
    def _check_travel_values(self):
        for expense in self:
            if expense.distance_km < 0:
                raise ValidationError('Distance (km) cannot be negative.')
            if expense.price_per_km < 0:
                raise ValidationError('Price per km cannot be negative.')
