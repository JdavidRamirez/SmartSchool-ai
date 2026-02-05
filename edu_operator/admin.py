from django.contrib import admin

# Register your models here.
from .models import Tutor, Student, Workshop, Enrollment, Attendance
admin.site.register(Tutor)
admin.site.register(Student)   
admin.site.register(Workshop)
admin.site.register(Enrollment)
admin.site.register(Attendance)
 
