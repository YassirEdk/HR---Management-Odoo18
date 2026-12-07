# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

MAX_SHIFTS = 5


class HrDepartmentType(models.Model):
    _inherit = 'hr.department.type'

    shift_ids = fields.One2many(
        'attendance.shift.config',
        'department_type_id',
        string='Horaires',
    )
    shift_count = fields.Integer(
        string='Horaires', compute='_compute_shift_count',
    )

    @api.depends('shift_ids')
    def _compute_shift_count(self):
        for rec in self:
            rec.shift_count = len(rec.shift_ids)

    @api.constrains('shift_ids')
    def _check_max_shifts(self):
        for rec in self:
            if len(rec.shift_ids) > MAX_SHIFTS:
                raise ValidationError(_(
                    "Un type de département peut avoir au plus %(max)s horaires "
                    "(« %(name)s » en a %(n)s).",
                    max=MAX_SHIFTS, name=rec.name, n=len(rec.shift_ids),
                ))
