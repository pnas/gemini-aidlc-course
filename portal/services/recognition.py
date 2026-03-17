import json
import requests
from django.core.exceptions import ValidationError
from django.conf import settings
from portal.models import Idea, User, WebhookLog

class RecognitionService:
    @staticmethod
    def finalize_recognition_cycle(admin_user):
        """
        Finalizes the cycle, identifies top 3 ideas, and triggers webhooks (BR-REC-01).
        """
        if admin_user.role != User.Role.ADMIN:
            raise ValidationError("Only admins can finalize the recognition cycle.")

        # Get top 3 ideas with a final score, ordered by score descending
        top_ideas = Idea.objects.filter(
            status__in=[Idea.Status.SUBMITTED, Idea.Status.UNDER_REVIEW],
            final_score__isnull=False
        ).order_by('-final_score')[:3]

        results = []
        for rank, idea in enumerate(top_ideas, start=1):
            idea.status = Idea.Status.RECOGNIZED
            idea.save()
            
            # Dispatch Webhook
            webhook_status = RecognitionService.dispatch_webhook(idea, rank)
            results.append({
                'idea_id': idea.id,
                'rank': rank,
                'webhook_status': webhook_status
            })
            
        return results

    @staticmethod
    def dispatch_webhook(idea, rank):
        """
        Sends the recognition payload to an external webhook (BR-INT-01).
        """
        webhook_url = getattr(settings, 'RECOGNITION_WEBHOOK_URL', None)
        if not webhook_url:
            return "SKIPPED: No webhook URL configured"

        # Calculate averages for payload
        evals = idea.evaluations.all()
        feasibility_avg = sum(e.feasibility for e in evals) / evals.count() if evals.exists() else 0
        impact_avg = sum(e.impact for e in evals) / evals.count() if evals.exists() else 0
        innovation_avg = sum(e.innovation for e in evals) / evals.count() if evals.exists() else 0

        payload = {
            "event": "IDEA_RECOGNITION",
            "rank": rank,
            "title": idea.title,
            "submitter": idea.submitter.get_full_name() or idea.submitter.username,
            "category": idea.category,
            "score_breakdown": {
                "total": float(idea.final_score),
                "feasibility": feasibility_avg,
                "impact": impact_avg,
                "innovation": innovation_avg
            },
            "link": f"{settings.SITE_URL}/portal/ideas/{idea.id}/" if hasattr(settings, 'SITE_URL') else ""
        }

        try:
            # Note: In a real production environment, this should be offloaded to Cloud Tasks
            # to handle retries and non-blocking execution as per NFRs.
            # For the prototype, we perform a direct POST and log it.
            response = requests.post(webhook_url, json=payload, timeout=10)
            status_code = response.status_code
        except requests.RequestException as e:
            status_code = 500
            
        # Log the attempt
        WebhookLog.objects.create(
            idea=idea,
            payload=payload,
            status_code=status_code
        )
        
        return status_code
