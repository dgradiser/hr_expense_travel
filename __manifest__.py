{
    'name': 'HR Expenses - Travel Expenses',
    'version': '19.0.1.0.0',
    'summary': 'Add travel-specific fields to expenses and a monthly travel report',
    'description': """
HR Expenses - Travel Expenses
==============================

Extends the Expenses app with a "Travel Expense" type that adds:
  * Departure date & time
  * Arrival date & time
  * Travel from / to (place A / place B)
  * Travel reason
  * Distance (km)
  * Price per km
  * Computed travel amount (distance x price per km)

Also adds a wizard to print a monthly PDF report of an employee's
travel expenses, with totals for distance and amount.
    """,
    'category': 'Human Resources/Expenses',
    'author': 'Custom',
    'depends': ['hr_expense'],
    'data': [
        'security/ir.model.access.csv',
        'views/hr_expense_views.xml',
        'wizard/hr_expense_travel_report_wizard_views.xml',
        'report/hr_expense_travel_report_templates.xml',
        'report/hr_expense_travel_report.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
