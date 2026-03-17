from django.test import TestCase
from django.db.utils import IntegrityError
from portal.models import User, Idea, Evaluation, WebhookLog

class UserModelTest(TestCase):
    def test_user_creation(self):
        user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='password123',
            role=User.Role.EMPLOYEE
        )
        self.assertEqual(user.username, 'testuser')
        self.assertEqual(user.role, User.Role.EMPLOYEE)
        self.assertTrue(user.check_password('password123'))

    def test_user_roles(self):
        self.assertEqual(User.Role.EMPLOYEE, 'EMPLOYEE')
        self.assertEqual(User.Role.PANEL_MEMBER, 'PANEL_MEMBER')
        self.assertEqual(User.Role.ADMIN, 'ADMIN')

class IdeaModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='employee1',
            email='emp1@example.com',
            password='password123',
            role=User.Role.EMPLOYEE
        )

    def test_idea_creation(self):
        idea = Idea.objects.create(
            title='Test Idea',
            description='This is a test description',
            category='Innovation',
            impact='High impact',
            status=Idea.Status.DRAFT,
            submitter=self.user
        )
        self.assertEqual(idea.title, 'Test Idea')
        self.assertEqual(idea.status, Idea.Status.DRAFT)
        self.assertEqual(idea.submitter, self.user)
        self.assertEqual(str(idea), 'Test Idea')

    def test_idea_status_choices(self):
        self.assertEqual(Idea.Status.DRAFT, 'DRAFT')
        self.assertEqual(Idea.Status.SUBMITTED, 'SUBMITTED')
        self.assertEqual(Idea.Status.UNDER_REVIEW, 'UNDER_REVIEW')
        self.assertEqual(Idea.Status.RECOGNIZED, 'RECOGNIZED')

class EvaluationModelTest(TestCase):
    def setUp(self):
        self.submitter = User.objects.create_user(
            username='employee1',
            email='emp1@example.com',
            password='password123',
            role=User.Role.EMPLOYEE
        )
        self.evaluator = User.objects.create_user(
            username='panel1',
            email='panel1@example.com',
            password='password123',
            role=User.Role.PANEL_MEMBER
        )
        self.idea = Idea.objects.create(
            title='Test Idea',
            description='Description',
            category='Tech',
            impact='High',
            submitter=self.submitter
        )

    def test_evaluation_creation(self):
        evaluation = Evaluation.objects.create(
            idea=self.idea,
            evaluator=self.evaluator,
            feasibility=8,
            impact=9,
            innovation=7,
            comments='Good idea'
        )
        self.assertEqual(evaluation.idea, self.idea)
        self.assertEqual(evaluation.evaluator, self.evaluator)
        self.assertEqual(evaluation.feasibility, 8)

    def test_unique_evaluation_per_user(self):
        Evaluation.objects.create(
            idea=self.idea,
            evaluator=self.evaluator,
            feasibility=5,
            impact=5,
            innovation=5
        )
        with self.assertRaises(IntegrityError):
            Evaluation.objects.create(
                idea=self.idea,
                evaluator=self.evaluator,
                feasibility=1,
                impact=1,
                innovation=1
            )

class WebhookLogModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='employee1',
            email='emp1@example.com',
            password='password123'
        )
        self.idea = Idea.objects.create(
            title='Test Idea',
            description='Description',
            category='Tech',
            impact='High',
            submitter=self.user
        )

    def test_webhook_log_creation(self):
        log = WebhookLog.objects.create(
            idea=self.idea,
            payload={'event': 'test'},
            status_code=200
        )
        self.assertEqual(log.idea, self.idea)
        self.assertEqual(log.payload, {'event': 'test'})
        self.assertEqual(log.status_code, 200)
