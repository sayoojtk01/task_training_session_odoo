# -*- coding: utf-8 -*-

from odoo import models, fields

class StudentAttendance(models.Model):
    _name = "students.attendance"
    _description = "Student Attendance"
    _rec_name = 'training_id'

    training_id = fields.Many2one('training.session', string="Training Session", required=True, ondelete='cascade')
    student_ids = fields.Many2many('res.partner', string="Students", required=True, domain="[('is_student','=',True)]")
    status = fields.Selection(string="Present",selection=[('present', 'Present'), ('not_present', 'Not Present')], default='not_present', required="1")