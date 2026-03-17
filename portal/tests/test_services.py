from django.test import TestCase
from django.core.exceptions import ValidationError
from portal.models import User, Idea, Evaluation, WebhookLog
from portal.services.idea import IdeaService
from portal.services.evaluation import EvaluationService
from portal.services.recognition import RecognitionService

class IdeaServiceTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='emp1', role=User.Role.EMPLOYEE)

    def test_create_draft(self):
        idea = IdeaService.create_draft(self.user, "Title", "Desc", "Cat", "Impact")
        self.assertEqual(idea.status, Idea.Status.DRAFT)

    def test_submit_idea_missing_fields(self):
        idea = IdeaService.create_draft(self.user, "", "", "Cat", "")
        with self.assertRaises(ValidationError) as cm:
            IdeaService.submit_idea(idea)
        self.assertIn('title', cm.exception.message_dict)
        self.assertIn('description', cm.exception.message_dict)
        self.assertIn('impact', cm.exception.message_dict)

    def test_submit_idea_success(self):
        idea = IdeaService.create_draft(self.user, "Title", "Desc", "Cat", "Impact")
        IdeaService.submit_idea(idea)
        self.assertEqual(idea.status, Idea.Status.SUBMITTED)

class EvaluationServiceTest(TestCase):
    def setUp(self):
        self.emp = User.objects.create_user(username='emp1', role=User.Role.EMPLOYEE)
        self.panel1 = User.objects.create_user(username='panel1', role=User.Role.PANEL_MEMBER)
        self.panel2 = User.objects.create_user(username='panel2', role=User.Role.PANEL_MEMBER)
        self.idea = IdeaService.create_draft(self.emp, "Title", "Desc", "Cat", "Impact")
        IdeaService.submit_idea(self.idea)

    def test_submit_evaluation_and_weighted_score(self):
        # BR-SCORE-01: Impact (50%), Innovation (30%), Feasibility (20%)
        # P1: Impact 10, Innovation 10, Feasibility 10 -> Weighted: 10
        EvaluationService.submit_evaluation(self.panel1, self.idea, 10, 10, 10)
        self.idea.refresh_from_db()
        self.assertEqual(float(self.idea.final_score), 10.0)

        # P2: Impact 5, Innovation 5, Feasibility 5 -> Weighted: 5
        # Average of 10 and 5 is 7.5
        EvaluationService.submit_evaluation(self.panel2, self.idea, 5, 5, 5)
        self.idea.refresh_from_db()
        self.assertEqual(float(self.idea.final_score), 7.5)

    def test_can_view_results_restriction(self):
        # BR-AUTH-01
        self.idea.status = Idea.Status.UNDER_REVIEW
        self.idea.save()
        
        # panel1 hasn't evaluated yet
        self.assertFalse(EvaluationService.can_view_results(self.panel1))
        
        EvaluationService.submit_evaluation(self.panel1, self.idea, 5, 5, 5)
        self.assertTrue(EvaluationService.can_view_results(self.panel1))

class RecognitionServiceTest(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user(username='admin', role=User.Role.ADMIN)
        self.emp = User.objects.create_user(username='emp', role=User.Role.EMPLOYEE)
        self.panel = User.objects.create_user(username='panel', role=User.Role.PANEL_MEMBER)
        
        # Create 4 ideas
        for i in range(4):
            idea = IdeaService.create_draft(self.emp, f"Idea {i}", "Desc", "Cat", "Impact")
            IdeaService.submit_idea(idea)
            # Higher score for lower index
            score = 10 - i
            EvaluationService.submit_evaluation(self.panel, idea, score, score, score)

    def test_finalize_recognition_cycle(self):
        results = RecognitionService.finalize_recognition_cycle(self.admin)
        self.assertEqual(len(results), 3)
        
        recognized_ideas = Idea.objects.filter(status=Idea.Status.RECOGNIZED)
        self.assertEqual(recognized_ideas.count(), 3)
        
        # Verify the one with score 7 (Idea 3) is NOT recognized (top 3 are scores 10, 9, 8)
        idea3 = Idea.objects.get(title="Idea 3")
        self.assertNotEqual(idea3.status, Idea.Status.RECOGNIZED)
