import random
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from lessons.models import Category, Lesson

User = get_user_model()

class Command(BaseCommand):
    help = "Create dummy lessons with categories"

    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=10,
            help="Number of dummy lessons to create (default: 10)"
        )

    def handle(self, *args, **options):
        count = options["count"]

        # Predefined categories
        categories = [
            ("Python Basics", "Learn the fundamentals of Python programming", "#FFD700"),
            ("Web Development", "Django and web-related lessons", "#00BFFF"),
            ("Data Science", "Data analysis, ML, and AI", "#32CD32"),
        ]

        category_objects = []
        for name, desc, color in categories:
            category, _ = Category.objects.get_or_create(
                name=name,
                defaults={"description": desc, "color": color}
            )
            category_objects.append(category)

        difficulties = ["beginner", "intermediate", "advanced"]

        for i in range(count):
            category = random.choice(category_objects)
            difficulty = random.choice(difficulties)

            lesson = Lesson.objects.create(
                title=f"Dummy Lesson {i+1}",
                description=f"This is the description for dummy lesson {i+1}.",
                content=f"Here goes the detailed content for dummy lesson {i+1}.",
                category=category,
                difficulty=difficulty,
                duration_minutes=random.randint(10, 90),
                points=random.randint(5, 50),
                order=i+1,
            )

            self.stdout.write(self.style.SUCCESS(f"Created: {lesson.title} in {category.name}"))
