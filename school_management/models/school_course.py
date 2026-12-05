# -*- coding: utf-8 -*-
from odoo import fields, models


class SchoolCourse(models.Model):
    _name = 'school.course'
    _description = "Course Model"

    name = fields.Char(string='Course title', required=True)
    description = fields.Text(string='Detailed course description')
    credits = fields.Integer(string='Course credits')
