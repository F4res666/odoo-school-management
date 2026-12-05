# -*- coding: utf-8 -*-
from datetime import date

from odoo import api, fields, models
from odoo.exceptions import ValidationError


class SchoolStudent(models.Model):
    _name = 'school.student'
    _description = "Student Model"
    # mail.thread gives the chatter (messages + history) at the bottom of the form
    _inherit = ['mail.thread']

    # Basic fields
    name = fields.Char(string='Student Name', required=True, default='New')
    roll_number = fields.Char(string='Roll Number', required=True, size=8)
    birthdate = fields.Date(string='Birthdate')
    profile_picture = fields.Binary(string='Student Picture')
    is_active = fields.Boolean(string='Is Active', default=True)
    total_marks = fields.Float(string='Total Marks', digits=(0, 5))

    # Computed field, stored in the database (store=True)
    age = fields.Integer(string='Age', compute='_compute_age', store=True)
    # Set by the onchange below
    is_underage = fields.Boolean(string='Is Underage')

    # Relational fields
    teacher_id = fields.Many2one('school.teacher', string='Teacher')
    courses_ids = fields.Many2many('school.course', string='Courses')
    exams_ids = fields.One2many('school.exam', 'student_id', string='Exams')

    # ---------- @api.constrains : data validation ----------
    @api.constrains('roll_number')
    def _check_roll_number_unique(self):
        for student in self:
            # Check if any other student has the same roll_number
            duplicate = self.search([
                ('roll_number', '=', student.roll_number),
                ('id', '!=', student.id),
            ])
            if duplicate:
                raise ValidationError(f"The Roll Number '{student.roll_number}' must be unique.")

    @api.constrains('birthdate')
    def _check_birthdate_not_future(self):
        for student in self:
            if student.birthdate and student.birthdate > date.today():
                raise ValidationError(f"The Birth Date cannot be in the future for {student.name}.")

    # ---------- @api.depends : computed field ----------
    @api.depends('birthdate')
    def _compute_age(self):
        for student in self:
            if student.birthdate:
                student.age = date.today().year - student.birthdate.year
            else:
                student.age = 0

    # ---------- @api.onchange : react in the form while typing ----------
    @api.onchange('birthdate')
    def _onchange_birthdate(self):
        if self.birthdate:
            self.is_underage = (date.today().year - self.birthdate.year) < 18
        else:
            self.is_underage = False
