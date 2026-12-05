# -*- coding: utf-8 -*-
from odoo import fields, models


class SchoolClassroom(models.Model):
    _name = 'school.classroom'
    _description = "Classroom Model"

    name = fields.Char(string='Classroom Name', required=True)
    code = fields.Char(string='Room Code', size=8)
    building = fields.Char(string='Building')
    capacity = fields.Integer(string='Capacity')
    teacher_id = fields.Many2one('school.teacher', string='Main Teacher')
    student_ids = fields.Many2many('school.student', string='Students')
    notes = fields.Text(string='Notes')
