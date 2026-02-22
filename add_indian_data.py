import os
import django
import random
from django.utils import timezone

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from students.models import Student, Category, Achievement

def add_indian_data():
    print("Adding Indian-themed data...")

    # 1. Create Indian Categories
    indian_categories = [
        ('Yoga & Wellness', 'Traditional Indian yoga and mental well-being achievements.'),
        ('Cricket', 'Achievements in the field of cricket.'),
        ('Classical Dance', 'Excellence in Bharatanatyam, Kathak, or other classical forms.'),
        ('Innovation & Research', 'Technical innovations and academic research papers.'),
        ('Social Service', 'Community service and social impact initiatives.')
    ]

    cat_objs = []
    for name, desc in indian_categories:
        cat, created = Category.objects.get_or_create(name=name, defaults={'description': desc})
        cat_objs.append(cat)
        if created:
            print(f"Created category: {name}")

    # 2. Create Indian Students
    indian_students = [
        ('Rahul Sharma', 'rahul.sharma@example.in', 'REG-IN001', 'B.Tech', '2022-2026', 'Computer Science'),
        ('Priya Patel', 'priya.patel@example.in', 'REG-IN002', 'B.Sc', '2023-2027', 'Information Technology'),
        ('Amit Singh', 'amit.singh@example.in', 'REG-IN003', 'M.Tech', '2024-2026', 'Electronics'),
        ('Sneha Reddy', 'sneha.reddy@example.in', 'REG-IN004', 'BCA', '2021-2024', 'Data Science'),
        ('Vikram Malhotra', 'vikram.m@example.in', 'REG-IN005', 'B.Com', '2022-2025', 'Management')
    ]

    student_objs = []
    for name, email, reg, course, batch, dept in indian_students:
        student, created = Student.objects.get_or_create(
            register_number=reg,
            defaults={
                'name': name,
                'email': email,
                'course': course,
                'batch': batch,
                'department': dept,
                'status': 'Active',
                'attendance_percentage': random.uniform(75.0, 98.0),
                'performance_score': random.choice(['Excellent', 'Good', 'Outstanding'])
            }
        )
        student_objs.append(student)
        if created:
            print(f"Created student: {name}")

    # 3. Create Achievements
    indian_achievements = [
        (student_objs[0], cat_objs[3], 'Smart India Hackathon Finalist', 'Developed an AI solution for rural healthcare.', 'Approved'),
        (student_objs[1], cat_objs[0], 'National Yoga Championship Winner', 'Won the gold medal in the All India Inter-University Yoga Meet.', 'Approved'),
        (student_objs[2], cat_objs[1], 'Best Batsman - Inter-College Trophy', 'Scored 250 runs across 4 matches in the regional tournament.', 'Approved'),
        (student_objs[3], cat_objs[2], 'Classical Dance Performance at Raj Bhavan', 'Recognized for Kathak performance during Republic Day celebrations.', 'Pending'),
        (student_objs[4], cat_objs[4], 'Clean India Initiative Lead', 'Organized a waste management drive in local schools.', 'Pending')
    ]

    for student, cat, title, desc, status in indian_achievements:
        ach, created = Achievement.objects.get_or_create(
            student=student,
            title=title,
            defaults={
                'description': desc,
                'category': cat,
                'date': timezone.now().date(),
                'status': status
            }
        )
        if created:
            print(f"Added achievement: {title} for {student.name}")

    print("✅ Successfully added Indian data!")

if __name__ == "__main__":
    add_indian_data()
