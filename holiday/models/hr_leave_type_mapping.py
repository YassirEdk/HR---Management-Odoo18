# -*- coding: utf-8 -*-
from odoo import models, fields

class HrLeaveType(models.Model):
    _inherit = "hr.leave.type"

    x_timeoff_category = fields.Selection(
        [
            ("payee", "Payée"),
            ("impayee", "Impayée"),
            ("maladie", "Maladie"),
            ("autres", "Autres"),
        ],
        string="Catégorie (correspondance)",
        required=True,
        default="payee",
        copy=False,
        help="Catégorie utilisée pour associer la catégorie de la demande de congé au bon type de congé.",
    )