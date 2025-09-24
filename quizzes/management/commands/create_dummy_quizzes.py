import random
from django.core.management.base import BaseCommand
from lessons.models import Lesson
from quizzes.models import Quiz, Question, Answer  # adjust if app name is different


class Command(BaseCommand):
    help = "Create dummy quizzes with questions and answers"

    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=5,
            help="Number of dummy quizzes to create (default: 5)"
        )

    def handle(self, *args, **options):
        count = options["count"]

        lessons = list(Lesson.objects.all())
        if not lessons:
            self.stdout.write(self.style.ERROR("⚠️ No lessons found. Please create lessons first."))
            return

        quiz_types = ["lesson", "practice", "assessment"]

        for i in range(count):
            lesson = random.choice(lessons)
            quiz_type = random.choice(quiz_types)

            quiz = Quiz.objects.create(
                title=f"Dummy Quiz {i+1}",
                description=f"This is a description for Dummy Quiz {i+1}.",
                lesson=lesson if quiz_type == "lesson" else None,
                quiz_type=quiz_type,
                time_limit_minutes=random.choice([10, 15, 20, 30, None]),
                passing_score=random.randint(50, 90),
                points_reward=random.randint(10, 50),
            )

            # Create dummy questions
            for q in range(1, 6):  # 5 questions per quiz
                question_type = random.choice(["multiple_choice", "true_false", "short_answer"])
                question = Question.objects.create(
                    quiz=quiz,
                    question_text=f"Sample Question {q} for {quiz.title}?",
                    question_type=question_type,
                    points=random.randint(1, 5),
                    order=q,
                )

                # Create answers if applicable
                if question_type == "multiple_choice":
                    for a in range(1, 4):  # 3 answer options
                        Answer.objects.create(
                            question=question,
                            answer_text=f"Option {a} for {question.question_text}",
                            is_correct=(a == 1),  # make first option correct
                            order=a,
                        )
                elif question_type == "true_false":
                    Answer.objects.create(question=question, answer_text="True", is_correct=True, order=1)
                    Answer.objects.create(question=question, answer_text="False", is_correct=False, order=2)

            self.stdout.write(self.style.SUCCESS(f"✅ Created quiz: {quiz.title} with {quiz.questions.count()} questions"))
