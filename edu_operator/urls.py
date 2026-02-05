
from django.urls import path
from django.views.generic import TemplateView # 
from .views import (
    # Class-Based Views
    TutorListView, TutorDetailView, TutorCreateView, TutorUpdateView, TutorDeleteView,
    StudentListView, StudentDetailView, StudentCreateView, StudentUpdateView, StudentDeleteView,
    WorkshopListView, WorkshopDetailView, WorkshopCreateView, WorkshopUpdateView, WorkshopDeleteView,
    WorkshopEnrollmentDetailView,ai_assistant_view,
    
    # Function-Based Views (You were missing these imports!)
    enroll_student,
    unenroll_student,
    mark_attendance
)

# FIXED: Name changed from 'url_patterns' to 'urlpatterns'
urlpatterns = [
    # 1. THE NEW HOME PAGE PATH
    path('', TemplateView.as_view(template_name='edu_operator/home.html'), name='home'),
    # --- TUTOR ---
    path('tutors/', TutorListView.as_view(), name='tutor_list'),
    path('tutors/<int:pk>/', TutorDetailView.as_view(), name='tutor_detail'),
    path('tutors/create/', TutorCreateView.as_view(), name='tutor_create'),
    path('tutors/<int:pk>/update/', TutorUpdateView.as_view(), name='tutor_update'),
    path('tutors/<int:pk>/delete/', TutorDeleteView.as_view(), name='tutor_delete'),

    # --- STUDENT ---
    path('students/', StudentListView.as_view(), name='student_list'),
    path('students/<int:pk>/', StudentDetailView.as_view(), name='student_detail'),
    path('students/create/', StudentCreateView.as_view(), name='student_create'),
    path('students/<int:pk>/update/', StudentUpdateView.as_view(), name='student_update'),
    path('students/<int:pk>/delete/', StudentDeleteView.as_view(), name='student_delete'),

    # --- WORKSHOP ---
    path('workshops/', WorkshopListView.as_view(), name='workshop_list'),
    path('workshops/<int:pk>/', WorkshopDetailView.as_view(), name='workshop_detail'),
    path('workshops/create/', WorkshopCreateView.as_view(), name='workshop_create'),
    path('workshops/<int:pk>/update/', WorkshopUpdateView.as_view(), name='workshop_update'),
    path('workshops/<int:pk>/delete/', WorkshopDeleteView.as_view(), name='workshop_delete'),

    # --- ENROLLMENT & ATTENDANCE (Operational) ---
    # I fixed the name to match your views.py redirect: 'workshop_enrollment_detail'
    path('workshops/<int:pk>/enrollments/', WorkshopEnrollmentDetailView.as_view(), name='workshop_enrollment_detail'),
    
    # You were missing these paths entirely!
    path('workshops/<int:workshop_id>/enroll/', enroll_student, name='enroll_student'),
    path('enrollments/<int:enrollment_id>/delete/', unenroll_student, name='unenroll_student'),
    path('workshops/<int:workshop_id>/attendance/', mark_attendance, name='mark_attendance'),

    path('ai-assistant/', ai_assistant_view, name='ai_assistant'),
]