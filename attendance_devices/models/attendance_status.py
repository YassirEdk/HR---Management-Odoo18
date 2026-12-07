from odoo import models, fields


class AttendanceStatusBucket(models.Model):
    """The 4 simplified statuses shown/filtered/grouped in the list view."""
    _name        = 'attendance.status.bucket'
    _description = 'Groupe de statuts de présence'
    _order       = 'sequence, id'

    name     = fields.Char(required=True, translate=True)
    code     = fields.Char(required=True, index=True)
    color    = fields.Integer(default=0)
    sequence = fields.Integer(default=10)

    _sql_constraints = [
        ('code_uniq', 'unique(code)', 'Le code du groupe doit être unique.'),
    ]


class AttendanceStatus(models.Model):
    """The 7 detailed statuses a single attendance record can carry."""
    _name        = 'attendance.status'
    _description = 'Statut de présence'
    _order       = 'sequence, id'

    name      = fields.Char(required=True, translate=True)
    code      = fields.Char(required=True, index=True)
    color     = fields.Integer(default=0)
    sequence  = fields.Integer(default=10)
    bucket_id = fields.Many2one('attendance.status.bucket', string='Groupe d’affichage', ondelete='set null')

    _sql_constraints = [
        ('code_uniq', 'unique(code)', 'Le code du statut doit être unique.'),
    ]
