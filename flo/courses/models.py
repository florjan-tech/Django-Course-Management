from django.db import models
from flo.student.views import Student
from flo.teacher.models import Teacher

class Course(models.Model):
  name = models.CharField(max_length=100)
  teacher = models.ForeignKey(
     Teacher,
     on_delete=models.CASCADE,
     related_name="courses"
  )
  starting_date = models.DateField()
  ending_date = models.DateField()
  number_of_students = models.IntegerField()
  student = models.ManyToManyField(
     Student,
     related_name="courses",
     blank=True
  )

students = models.ManyToManyField(Student, related_name='courses', blank=True)

def __str__(self):
    return self.title

def unroll_student(self, student):
    if self.students.filter(id=student.id).exists():
        self.students.remove(student)
        return True, "Student unrolled from course"
    return False, "Student is not enrolled in this course"