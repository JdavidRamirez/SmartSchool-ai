from django.db import models
from django.utils import timezone

# 1. THE TUTOR (The Teacher)
class Tutor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    specialty = models.CharField(max_length=100, help_text="e.g., Data Science, English, Math")

    def __str__(self):
        return self.name


# 2. THE WORKSHOP (The Course)
class Workshop(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tutor = models.ForeignKey(Tutor, on_delete=models.CASCADE, related_name='workshops')
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return self.title
    
# 3. THE STUDENT (The Learner)
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name
    
# 4. THE ENROLLMENT (The Registration)
class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    workshop = models.ForeignKey(Workshop, on_delete=models.CASCADE, related_name='enrollments')
    enrollment_date = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('student', 'workshop')

    def __str__(self):
        return f"{self.student.name} enrolled in {self.workshop.title}"
    
# 5. THE ATTENDANCE (The Class Meeting)
class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_records')
    workshop = models.ForeignKey(Workshop, on_delete=models.CASCADE, related_name='attendance_records')
    date = models.DateField()
    present = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.student.name} - {self.workshop.title} - {self.date}"