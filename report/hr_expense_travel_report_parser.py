import calendar

from odoo import models


MONTH_NAMES = {
    '1': 'Januar', '2': 'Februar', '3': 'Marec', '4': 'April',
    '5': 'Maj', '6': 'Junij', '7': 'Julij', '8': 'August',
    '9': 'September', '10': 'Oktober', '11': 'November', '12': 'December',
}


class ReportHrExpenseTravelMonthly(models.AbstractModel):
    _name = 'report.hr_expense_travel.report_hr_expense_travel_monthly'
    _description = 'Monthly Travel Expense Report'

    def _get_report_values(self, docids, data=None):
        wizards = self.env['hr.expense.travel.report.wizard'].browse(docids)

        report_lines = []
        for wizard in wizards:
            month = int(wizard.month)
            year = wizard.year
            last_day = calendar.monthrange(year, month)[1]
            date_from = f'{year}-{month:02d}-01'
            date_to = f'{year}-{month:02d}-{last_day}'

            expenses = self.env['hr.expense'].search([
                ('employee_id', '=', wizard.employee_id.id),
                ('is_travel_expense', '=', True),
                ('departure_date', '>=', date_from),
                ('departure_date', '<=', date_to),
            ], order='departure_date asc')

            total_distance = sum(expenses.mapped('distance_km'))
            total_amount = sum(expenses.mapped('travel_total_amount'))

            report_lines.append({
                'wizard': wizard,
                'employee': wizard.employee_id,
                'month_name': MONTH_NAMES.get(wizard.month, ''),
                'year': year,
                'expenses': expenses,
                'total_distance': total_distance,
                'total_amount': total_amount,
                'currency': expenses[:1].currency_id or self.env.company.currency_id,
            })

        return {
            'doc_ids': docids,
            'doc_model': 'hr.expense.travel.report.wizard',
            'docs': wizards,
            'report_lines': report_lines,
        }
