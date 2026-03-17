from django.core.exceptions import ValidationError
from django.db.models import Avg
from portal.models import Evaluation, Idea, User

class EvaluationService:
    @staticmethod
    def submit_evaluation(evaluator, idea, feasibility, impact, innovation, comments=""):
        """
        Submits a panel member's evaluation for an idea.
        """
        if evaluator.role != User.Role.PANEL_MEMBER:
            raise ValidationError("Only panel members can evaluate ideas.")
        
        # Ensure idea is in a state that can be reviewed
        if idea.status not in [Idea.Status.SUBMITTED, Idea.Status.UNDER_REVIEW]:
            # Automatically transition to UNDER_REVIEW if it was SUBMITTED
            if idea.status == Idea.Status.SUBMITTED:
                idea.status = Idea.Status.UNDER_REVIEW
                idea.save()
            else:
                raise ValidationError("Idea is not in a state for evaluation.")

        evaluation, created = Evaluation.objects.update_or_create(
            idea=idea,
            evaluator=evaluator,
            defaults={
                'feasibility': feasibility,
                'impact': impact,
                'innovation': innovation,
                'comments': comments
            }
        )
        
        # Recalculate the idea's final score after each submission
        EvaluationService.calculate_final_score(idea)
        
        return evaluation

    @staticmethod
    def calculate_final_score(idea):
        """
        Calculates aggregate score using weighted average (BR-SCORE-01).
        Weights: Impact (50%), Innovation (30%), Feasibility (20%).
        """
        evaluations = idea.evaluations.all()
        if not evaluations.exists():
            idea.final_score = None
            idea.save()
            return None

        total_weighted_score = 0
        for eval in evaluations:
            weighted = (eval.impact * 0.5) + (eval.innovation * 0.3) + (eval.feasibility * 0.2)
            total_weighted_score += weighted
        
        idea.final_score = total_weighted_score / evaluations.count()
        idea.save()
        return idea.final_score

    @staticmethod
    def can_view_results(user):
        """
        Enforces BR-AUTH-01: Panel members cannot see results if they have pending reviews.
        """
        if user.role != User.Role.PANEL_MEMBER:
            return True # Employees and Admins can view based on other permissions
        
        # Check for ideas assigned/under review where this user hasn't submitted an evaluation
        # Note: Current requirements don't explicitly define 'assignment', 
        # but BR-AUTH-01 mentions "assigned Ideas with status UNDER_REVIEW".
        # We'll check if there are any ideas in UNDER_REVIEW that the user hasn't evaluated.
        
        pending_count = Idea.objects.filter(status=Idea.Status.UNDER_REVIEW).exclude(
            evaluations__evaluator=user
        ).count()
        
        return pending_count == 0
