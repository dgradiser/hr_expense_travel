from odoo import models, fields, api
from odoo.exceptions import UserError
import calendar


MONTH_SELECTION = [
    ('1', 'Januar'), ('2', 'Februar'), ('3', 'Marec'), ('4', 'April'),
    ('5', 'Maj'), ('6', 'Junij'), ('7', 'Julij'), ('8', 'August'),
    ('9', 'September'), ('10', 'Oktober'), ('11', 'November'), ('12', 'December'),
]


class HrExpenseTravelReportWizard(models.TransientModel):
    _name = 'hr.expense.travel.report.wizard'
    _description = 'Monthly Travel Expense Report Wizard'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        required=True,
        default=lambda self: self.env.user.employee_id,
    )
    month = fields.Selection(
        MONTH_SELECTION,
        string='Month',
        required=True,
        default=lambda self: str(fields.Date.context_today(self).month),
    )
    year = fields.Integer(
        string='Year',
        required=True,
        default=lambda self: fields.Date.context_today(self).year,
    )

    def _get_date_range(self):
        month = int(self.month)
        year = self.year
        last_day = calendar.monthrange(year, month)[1]
        date_from = fields.Date.to_date(f'{year}-{month:02d}-01')
        date_to = fields.Date.to_date(f'{year}-{month:02d}-{last_day}')
        return date_from, date_to

    def action_print_report(self):
        self.ensure_one()
        date_from, date_to = self._get_date_range()
        domain = [
            ('employee_id', '=', self.employee_id.id),
            ('is_travel_expense', '=', True),
            ('date', '>=', date_from),
            ('date', '<=', date_to),
        ]
        expenses = self.env['hr.expense'].search(domain)
        if not expenses:
            raise UserError(
                'No travel expenses were found for %s in %s %s.'
                % (self.employee_id.name, dict(MONTH_SELECTION)[self.month], self.year)
            )
        return self.env.ref(
            'hr_expense_travel.action_report_hr_expense_travel_monthly'
        ).report_action(self)
