import os
from django.shortcuts import redirect, render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from dotenv import load_dotenv
from .models import Tutor, Workshop, Student, Enrollment, Attendance
from .forms import TutorForm, WorkshopForm, StudentForm, EnrollmentForm, AttendanceForm
from django.urls import reverse_lazy
import google.generativeai as genai
from django.utils.dateparse import parse_date

# 1. VIEWS FOR TUTOR

#List view
class TutorListView(ListView):
    model = Tutor
    template_name = 'edu_operator/tutor_list.html'
    context_object_name = 'tutors'

# Detail view
class TutorDetailView(DetailView):
    model = Tutor
    template_name = 'edu_operator/tutor_detail.html'
    context_object_name = 'tutor'

# Create view
class TutorCreateView(CreateView):
    model = Tutor
    form_class = TutorForm
    template_name = 'edu_operator/generic_form.html'
    success_url = reverse_lazy('tutor_list')

# Update view
class TutorUpdateView(UpdateView):
    model = Tutor
    form_class = TutorForm
    template_name = 'edu_operator/generic_form.html'
    success_url = reverse_lazy('tutor_list')

# Delete view
class TutorDeleteView(DeleteView):
    model = Tutor
    template_name = 'edu_operator/generic_confirm_delete.html'
    success_url = reverse_lazy('tutor_list')


# 2. VIEWS FOR STUDENT

# List view
class StudentListView(ListView):
    model = Student
    template_name = 'edu_operator/student_list.html'
    context_object_name = 'students'

# Detail view
class StudentDetailView(DetailView):
    model = Student
    template_name = 'edu_operator/student_detail.html'
    context_object_name = 'student'

# Create view
class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'edu_operator/generic_form.html'
    success_url = reverse_lazy('student_list')

# Update view
class StudentUpdateView(UpdateView):   
    model = Student
    form_class = StudentForm
    template_name = 'edu_operator/generic_form.html'
    success_url = reverse_lazy('student_list')

# Delete view
class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'edu_operator/generic_confirm_delete.html'
    success_url = reverse_lazy('student_list')

# 3. VIEWS FOR WORKSHOP follow the same pattern as above

# List view
class WorkshopListView(ListView):
    model = Workshop
    template_name = 'edu_operator/workshop_list.html'
    context_object_name = 'workshops'

# Detail view
class WorkshopDetailView(DetailView):
    model = Workshop
    template_name = 'edu_operator/workshop_detail.html'
    context_object_name = 'workshop'

# Create view
class WorkshopCreateView(CreateView):
    model = Workshop
    form_class = WorkshopForm
    template_name = 'edu_operator/generic_form.html'
    success_url = reverse_lazy('workshop_list')

# Update view
class WorkshopUpdateView(UpdateView):
    model = Workshop
    form_class = WorkshopForm
    template_name = 'edu_operator/generic_form.html'
    success_url = reverse_lazy('workshop_list')

# Delete view
class WorkshopDeleteView(DeleteView):
    model = Workshop
    template_name = 'edu_operator/generic_confirm_delete.html'
    success_url = reverse_lazy('workshop_list')

# 4. Displays the worshop info and the list of enrolled students
class WorkshopEnrollmentDetailView(DetailView):
    model = Workshop
    template_name = 'edu_operator/workshop_enrollment_detail.html'
    context_object_name = 'workshop'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['enrollments'] = Enrollment.objects.filter(workshop=self.object)
        return context

# 5. Create and remove enrollments for students in workshops

def enroll_student(request, workshop_id):
    workshop = Workshop.objects.get(id=workshop_id)
    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            enrollment = form.save(commit=False)
            enrollment.workshop = workshop
            enrollment.save()
            return redirect('workshop_enrollment_detail', pk=workshop.id)
    else:
        form = EnrollmentForm(initial={'workshop': workshop})
    return render(request, 'edu_operator/enroll_student.html', {'form': form, 'workshop': workshop})

def unenroll_student(request, enrollment_id):
    enrollment = Enrollment.objects.get(id=enrollment_id)
    workshop_id = enrollment.workshop.id
    enrollment.delete()
    return redirect('workshop_enrollment_detail', pk=workshop_id)

# 6. Bulk attendance marking view
def mark_attendance(request, workshop_id):
    workshop = Workshop.objects.get(id=workshop_id)
    enrollments = Enrollment.objects.filter(workshop=workshop)
    if request.method == 'POST':
        for enrollment in enrollments:
            present = request.POST.get(f'present_{enrollment.student.id}') == 'on'
            Attendance.objects.update_or_create(
                student=enrollment.student,
                workshop=workshop,
                date=request.POST.get('date'),
                defaults={'present': present}
            )
        return redirect('workshop_enrollment_detail', pk=workshop.id)
    return render(request, 'edu_operator/mark_attendance.html', {'workshop': workshop, 'enrollments': enrollments}) 




# 1. Load Environment
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# ==========================================
# 2. DEFINE THE TOOLS (The Action Functions)
# ==========================================

def create_workshop(title: str, tutor_name: str, date_str: str, description: str):
    """
    Creates a new workshop.
    Args:
        title: Title of the workshop.
        tutor_name: Name of the tutor (must exist in the system).
        date_str: Date in 'YYYY-MM-DD' format.
        description: Short description of the workshop.
    """
    try:
        # Find the tutor (AI sends a name, we need the Object)
        tutor = Tutor.objects.filter(name__icontains=tutor_name).first()
        if not tutor:
            return f"Error: Tutor '{tutor_name}' not found. Please create the tutor first."
        
        # Create the workshop
        Workshop.objects.create(
            title=title,
            tutor=tutor,
            start_date=parse_date(date_str),
            end_date=parse_date(date_str),  # Assuming single-day workshop for simplicity
            description=description
        )
        return f"Success: Workshop '{title}' created for {date_str} with tutor {tutor.name}."
    except Exception as e:
        return f"Error creating workshop: {str(e)}"

def update_workshop_date(workshop_title: str, new_date_str: str):
    """
    Updates the date of an existing workshop.
    Args:
        workshop_title: The exact or partial title of the workshop.
        new_date_str: The new date in 'YYYY-MM-DD' format.
    """
    try:
        workshop = Workshop.objects.filter(title__icontains=workshop_title).first()
        if workshop:
            workshop.start_date = parse_date(new_date_str)
            workshop.save()
            return f"Success: Rescheduled '{workshop.title}' to {new_date_str}."
        return f"Error: Workshop '{workshop_title}' not found."
    except Exception as e:
        return f"Error updating workshop: {str(e)}"

def delete_workshop(workshop_title: str):
    """
    Deletes a workshop from the database.
    Args:
        workshop_title: The exact or partial title of the workshop to delete.
    """
    try:
        workshop = Workshop.objects.filter(title__icontains=workshop_title).first()
        if workshop:
            title = workshop.title
            workshop.delete()
            return f"Success: Deleted workshop '{title}'."
        return f"Error: Workshop '{workshop_title}' not found."
    except Exception as e:
        return f"Error deleting workshop: {str(e)}"

# ==========================================
# 3. THE VIEW
# ==========================================

def ai_assistant_view(request):
    ai_response = "Hello! I can help you manage workshops. Try 'Create a Python class with [Tutor Name] next [yyy-mm-dd]'."
    user_query = ""

    if request.method == "POST":
        user_query = request.POST.get("query")
        
        # --- A. CONTEXT PREPARATION (RAG) ---
        # We give the AI the current list so it knows what to delete/update
        workshops = Workshop.objects.all()
        tutors = Tutor.objects.all()
        
        current_data = "--- CURRENT DATABASE STATE ---\n"
        current_data += "Tutors available: " + ", ".join([t.name for t in tutors]) + "\n"
        current_data += "Existing Workshops:\n"
        for w in workshops:
            current_data += f"- {w.title} (Date: {w.start_date}, Tutor: {w.tutor.name})\n"
        
        # --- B. PROMPT ENGINEERING ---
        prompt = (
            f"You are a School Administrator AI. Use the provided tools to manage workshops.\n"
            f"Always answer in plain text. Do not use Markdown (no **bold**).\n"
            f"{current_data}\n"
            f"USER REQUEST: {user_query}"
        )

        # --- C. GENERATION WITH TOOLS ---
        # List of functions we allow the AI to use
        tools_list = [create_workshop, update_workshop_date, delete_workshop]
        
        try:
            # We use gemini-1.5-flash (or pro) which supports tools well
            model = genai.GenerativeModel("gemini-2.5-flash", tools=tools_list)
            
            # Start chat with automatic function calling enabled
            chat = model.start_chat(enable_automatic_function_calling=True)
            response = chat.send_message(prompt)
            
            ai_response = response.text
        except Exception as e:
            ai_response = f"AI Error: {str(e)}"

    return render(request, "edu_operator/ai_chat.html", {"response": ai_response, "query": user_query})