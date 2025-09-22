# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError


class TrainingSession(models.Model):
    _name = "training.session"
    _description = "Training Session"
    _order = "start_date desc"
    _rec_name = 'name'

    name = fields.Char(string="Title", required=True)
    start_date = fields.Datetime(string="Start Date")
    end_date = fields.Datetime(string="End Date")
    trainer_id = fields.Many2one('res.users', string="Trainer", required=True,
                                 domain=lambda self: self._get_trainer_domain())
    student_ids = fields.Many2many('res.partner', 'training_session_partner_rel', 'session_id', 'partner_id',
                                   string="Students", domain="[('is_student','=',True)]")
    state = fields.Selection(
        [('draft', 'Draft'), ('ongoing', 'Ongoing'), ('complete', 'Completed'), ('cancel', 'Cancelled')],
        default='draft', string="Status")
    student_attendance_ids = fields.One2many('students.attendance', 'training_id', string="Attendances")

    def _get_trainer_domain(self):
        """ Domain for trainer user """
        group = self.env.ref("training_sessions.group_training_sessions_trainer", raise_if_not_found=False)
        return [("groups_id", "in", [group.id])] if group else []

    def action_ongoing_session(self):
        """Start the session and create two attendance records: Present & Not Present"""
        for rec in self:
            if rec.state != 'draft':
                raise UserError("Only draft sessions can be ongoing.")

            all_students = self.env['res.partner'].search([('is_student', '=', True)])
            session_students = rec.student_ids
            not_present_students = all_students - session_students

            self.env['students.attendance'].create({
                'training_id': rec.id,
                'student_ids': [(6, 0, not_present_students.ids)],
                'status': 'not_present',
            })

            self.env['students.attendance'].create({
                'training_id': rec.id,
                'student_ids': [(6, 0, session_students.ids)],
                'status': 'present',
            })

            if not rec.start_date:
                rec.start_date = fields.Datetime.now()
            rec.state = 'ongoing'

    def action_complete_session(self):
        """ Complete the session """
        for rec in self:
            if rec.state == 'ongoing':
                #
                rec.state = 'complete'
                rec.end_date = fields.Datetime.now()
            else:
                raise UserError("Only ongoing sessions can be completed.")

    def action_cancel_session(self):
        """ Cancel the session """
        for rec in self:
            if not rec.state == 'complete':
                rec.state = 'cancel'
            else:
                raise UserError("Complete sessions can not be cancelled.")

    def action_view_student_attendance(self):
        """ View students attendance """
        self.ensure_one()
        return {
            'name': 'Attendances',
            'type': 'ir.actions.act_window',
            'res_model': 'students.attendance',
            'view_mode': 'list,form',
            'domain': [('training_id', '=', self.id)],
            'context': {
                'default_training_id': self.id,
                'create': False,
                'edit': False,
                'group_by': 'status'
            },
        }

    def unlink(self):
        """ Restrict delete record """
        for rec in self:
            if rec.state != 'draft':
                raise ValidationError("You can only delete training sessions in Draft state")
        return super().unlink()
