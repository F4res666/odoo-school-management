# Odoo School Management Module 🎓

A custom **Odoo 19** module to manage a school: students, teachers, courses, classrooms and exams. Built for the *ERP: development and customization* course of my Big Data degree at EPI Sousse.

## Features

| Model | What it stores |
|---|---|
| `school.student` | Name, roll number, birthdate, computed age, active flag, total marks, teacher, courses and exams |
| `school.teacher` | Teachers, linked to students and classrooms |
| `school.course` | Courses, linked to students (many-to-many) |
| `school.exam` | Exams of each student (one-to-many, deleted with the student) |
| `school.classroom` | Classrooms with a main teacher and their students |
| `res.partner` (extended) | Adds a birthdate to Odoo contacts, with a default value on creation |

### Odoo development concepts used

- **Models and relations**: `Many2one`, `One2many` and `Many2many` fields
- **Validation** with `@api.constrains`: unique roll number, birthdate not in the future
- **Computed fields** with `@api.depends` (age from birthdate, stored)
- **Form reactions** with `@api.onchange`
- **Inheritance** of a core model (`res.partner`) and of its form view
- **Views**: list, form and kanban views, menus, and the chatter on the student form
- **Security**: access rights in `ir.model.access.csv`

## Install

1. Copy the `school_management` folder into your Odoo **addons** path.
2. Restart Odoo, turn on developer mode, then **Apps › Update Apps List**.
3. Search for **School Management** and click **Activate**.

The module depends on `base` and `mail`.

## Tech

Odoo 19 · Python · XML · PostgreSQL (Odoo's database)

---
Made by **Fares Ghazali**, Big Data student at EPI Sousse.
