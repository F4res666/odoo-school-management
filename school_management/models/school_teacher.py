# -*- coding: utf-8 -*-
from odoo import fields, models


class SchoolTeacher(models.Model):
    _name = 'school.teacher'
    _description = "Teacher Model"

    name = fields.Char(string='Teacher Name', required=True)
    birthdate = fields.Date(string='Birthdate')
    profile_picture = fields.Binary(string='Teacher Picture')
    hire_date = fields.Date(string='Hire Date')
    bio = fields.Text(string='Teacher biography')
    is_active = fields.Boolean(string='Is Active', default=True)
