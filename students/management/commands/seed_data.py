from django.core.management.base import BaseCommand
from students.models import Student, Category, Achievement
from faker import Faker
import random
from django.utils import timezone

class Command(BaseCommand):
    help = 'Seeds the database with dummy data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')
        fake = Faker()

        # Create Categories
        categories = ['Academic', 'Sports', 'Cultural', 'Social Service', 'Technical']
        category_objs = []
        for name in categories:
            cat, created = Category.objects.get_or_create(name=name, defaults={'description': fake.text()})
            category_objs.append(cat)
            if created:
                self.stdout.write(f'Created category: {name}')

        # Create Students
        courses = ['B.Tech', 'M.Tech', 'BCA', 'MCA', 'B.Sc']
        depts = ['Computer Science', 'Electrical', 'Mechanical', 'Civil', 'Information Technology']
        batches = ['2022-2026', '2023-2027', '2021-2025']
        
        students = []
        for _ in range(30):
            name = fake.name()
            email = fake.unique.email()
            reg_num = fake.unique.bothify(text='REG-#####')
            
            student = Student.objects.create(
                name=name,
                email=email,
                register_number=reg_num,
                course=random.choice(courses),
                batch=random.choice(batches),
                department=random.choice(depts),
                status=random.choice(['Active', 'Active', 'Active', 'Inactive']) # Mostly active
            )
            students.append(student)
            
        self.stdout.write(self.style.SUCCESS('Successfully seeded 30 students'))

        # Create Achievements
        titles = ['Best Programmer', 'Chess Winner', 'Volleyball Runner', 'Coding Hackathon 1st Place', 'Dean\'s List']
        statuses = ['Approved', 'Rejected', 'Pending']
        
        for _ in range(20):
            Achievement.objects.create(
                student=random.choice(students),
                title=random.choice(titles),
                description=fake.paragraph(),
                category=random.choice(category_objs),
                date=fake.date_this_year(),
                status=random.choice(statuses)
            )
        self.stdout.write(self.style.SUCCESS('Seeded achievements'))
