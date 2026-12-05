# -*- coding: utf-8 -*-
{
    'name': 'School Management',
    'summary': 'Manage students, teachers, courses and exams',
    'author': 'Fares',
    'website': '',
    'version': '19.0.1.0.0',
    'category': 'Education',
    # 'mail' is needed for the <chatter/> in the student form
    'depends': ['base', 'mail'],
    'data': [
        # security
        'security/ir.model.access.csv',
        # views (menus first, so the other files can use them)
        'views/base_menu.xml',
        'views/school_student_views.xml',
        'views/school_teacher_views.xml',
        'views/school_course_views.xml',
        'views/school_exam_views.xml',
        'views/school_classroom_views.xml',
        'views/res_partner_views.xml',
    ],
    'auto_install': False,
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
