from django.contrib import admin

from flo.courses.models import Course
admin.site.register(Course)
from flo.student.models import Student
admin.site.register(Student)
from flo.teacher.models import Teacher
admin.site.register(Teacher)


