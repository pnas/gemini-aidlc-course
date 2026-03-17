from django.core.exceptions import ValidationError
from portal.models import Idea

class IdeaService:
    @staticmethod
    def create_draft(submitter, title, description, category, impact):
        """
        Creates an Idea in DRAFT status.
        """
        return Idea.objects.create(
            submitter=submitter,
            title=title,
            description=description,
            category=category,
            impact=impact,
            status=Idea.Status.DRAFT
        )

    @staticmethod
    def update_draft(idea, title=None, description=None, category=None, impact=None):
        """
        Updates an existing DRAFT Idea.
        """
        if idea.status != Idea.Status.DRAFT:
            raise ValidationError("Only draft ideas can be edited.")
        
        if title: idea.title = title
        if description: idea.description = description
        if category: idea.category = category
        if impact: idea.impact = impact
        
        idea.save()
        return idea

    @staticmethod
    def submit_idea(idea):
        """
        Submits an Idea, changing its status from DRAFT to SUBMITTED.
        Ensures mandatory fields are present (BR-SUB-01).
        """
        if idea.status != Idea.Status.DRAFT:
            raise ValidationError("Only draft ideas can be submitted.")

        # BR-SUB-01: An Idea cannot be submitted if any of the mandatory fields are empty.
        errors = {}
        if not idea.title:
            errors['title'] = "Title is mandatory for submission."
        if not idea.description:
            errors['description'] = "Description is mandatory for submission."
        if not idea.impact:
            errors['impact'] = "Impact is mandatory for submission."
        
        if errors:
            raise ValidationError(errors)

        idea.status = Idea.Status.SUBMITTED
        idea.save()
        return idea
