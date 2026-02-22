from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from .models import Student, Category, Achievement
from .forms import StudentForm, CategoryForm, AchievementForm

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'students/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'students/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    total_students = Student.objects.count()
    total_categories = Category.objects.count()
    total_achievements = Achievement.objects.count()
    
    # Data for charts (students per course)
    courses = Student.objects.values('course').annotate(count=Count('id'))
    course_names = [c['course'] for c in courses]
    course_counts = [c['count'] for c in courses]

    recent_students = Student.objects.order_by('-created_at')[:5]

    context = {
        'total_students': total_students,
        'total_categories': total_categories,
        'total_achievements': total_achievements,
        'course_names': course_names,
        'course_counts': course_counts,
        'recent_students': recent_students,
    }
    return render(request, 'students/dashboard.html', context)

@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    achievements = student.achievements.all().order_by('-date')
    
    context = {
        'student': student,
        'achievements': achievements,
    }
    return render(request, 'students/student_detail.html', context)

@login_required
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Add Student'})

@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_detail', pk=student.pk)
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Edit Student'})

@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})

@login_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'students/category_list.html', {'categories': categories})

@login_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'students/group_form.html', {'form': form, 'title': 'Add Category'})

@login_required
def achievement_list(request):
    achievements = Achievement.objects.all()
    return render(request, 'students/achievement_list.html', {'achievements': achievements})

@login_required
def achievement_create(request):
    if request.method == 'POST':
        form = AchievementForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('achievement_list')
    else:
        form = AchievementForm()
    return render(request, 'students/achievement_form.html', {'form': form, 'title': 'Add Achievement'})

@login_required
def achievement_update(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)
    if request.method == 'POST':
        form = AchievementForm(request.POST, request.FILES, instance=achievement)
        if form.is_valid():
            form.save()
            return redirect('achievement_list')
    else:
        form = AchievementForm(instance=achievement)
    return render(request, 'students/achievement_form.html', {'form': form, 'title': 'Edit Achievement'})

@login_required
def achievement_delete(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)
    if request.method == 'POST':
        achievement.delete()
        return redirect('achievement_list')
    return redirect('achievement_list')

@login_required
def update_achievement_status(request, pk, status):
    achievement = get_object_or_404(Achievement, pk=pk)
    if status in ['Approved', 'Rejected', 'Pending']:
        achievement.status = status
        achievement.save()
    return redirect(request.META.get('HTTP_REFERER', 'achievement_list'))

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import JsonResponse # Added for AJAX response
from .models import Student, Category, Achievement
from .forms import StudentForm, CategoryForm, AchievementForm

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'students/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'students/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    total_students = Student.objects.count()
    total_categories = Category.objects.count()
    total_achievements = Achievement.objects.count()
    
    # Data for charts (students per course)
    courses = Student.objects.values('course').annotate(count=Count('id'))
    course_names = [c['course'] for c in courses]
    course_counts = [c['count'] for c in courses]

    recent_students = Student.objects.order_by('-created_at')[:5]

    context = {
        'total_students': total_students,
        'total_categories': total_categories,
        'total_achievements': total_achievements,
        'course_names': course_names,
        'course_counts': course_counts,
        'recent_students': recent_students,
    }
    return render(request, 'students/dashboard.html', context)

@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    achievements = student.achievements.all().order_by('-date')
    
    context = {
        'student': student,
        'achievements': achievements,
    }
    return render(request, 'students/student_detail.html', context)

@login_required
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Add Student'})

@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_detail', pk=student.pk)
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Edit Student'})

@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})

@login_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'students/category_list.html', {'categories': categories})

@login_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'students/group_form.html', {'form': form, 'title': 'Add Category'})

@login_required
def achievement_list(request):
    achievements = Achievement.objects.all()
    return render(request, 'students/achievement_list.html', {'achievements': achievements})

@login_required
def achievement_create(request):
    if request.method == 'POST':
        form = AchievementForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('achievement_list')
    else:
        form = AchievementForm()
    return render(request, 'students/achievement_form.html', {'form': form, 'title': 'Add Achievement'})

@login_required
def achievement_update(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)
    if request.method == 'POST':
        form = AchievementForm(request.POST, request.FILES, instance=achievement)
        if form.is_valid():
            form.save()
            return redirect('achievement_list')
    else:
        form = AchievementForm(instance=achievement)
    return render(request, 'students/achievement_form.html', {'form': form, 'title': 'Edit Achievement'})

@login_required
def achievement_delete(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)
    if request.method == 'POST':
        achievement.delete()
        return redirect('achievement_list')
    return redirect('achievement_list')

@login_required
def update_achievement_status(request, pk, status):
    achievement = get_object_or_404(Achievement, pk=pk)
    if status in ['Approved', 'Rejected', 'Pending']:
        achievement.status = status
        achievement.save()
    return redirect(request.META.get('HTTP_REFERER', 'achievement_list'))

@login_required
def update_student_status(request, pk, status):
    student = get_object_or_404(Student, pk=pk)
    if status in ['Active', 'Inactive']:
        student.status = status
        student.save()
    return redirect(request.META.get('HTTP_REFERER', 'student_list'))

@login_required
def update_achievement_status_ajax(request):
    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        achievement_id = request.POST.get('achievement_id')
        new_status = request.POST.get('status')
        try:
            achievement = get_object_or_404(Achievement, pk=achievement_id)
            if new_status in ['Approved', 'Rejected', 'Pending']:
                achievement.status = new_status
                achievement.save()
                return JsonResponse({'success': True})
            else:
                return JsonResponse({'success': False, 'error': 'Invalid status'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    return JsonResponse({'success': False, 'error': 'Invalid request'})

