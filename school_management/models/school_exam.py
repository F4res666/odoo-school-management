# -*- coding: utf-8 -*-
from odoo import fields, models


class SchoolExam(models.Model):
    _name = 'school.exam'
    _description = "School Exam Model"

    name = fields.Char(string='Exam name', required=True)
    date = fields.Datetime(string='Exam date and time')
    # Needed by the One2many exams_ids on the student
    student_id = fields.Many2one('school.student', string='Student', ondelete='cascade')
