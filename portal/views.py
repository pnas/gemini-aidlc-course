from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.contrib import messages
from django.http import HttpResponse
from portal.models import Idea, User
from portal.services.idea import IdeaService
from portal.services.evaluation import EvaluationService
from portal.services.recognition import RecognitionService

@login_required
def dashboard(request):
    """
    General dashboard for users to see their own ideas.
    """
    user_ideas = Idea.objects.filter(submitter=request.user).order_by('-created_at')
    return render(request, 'portal/dashboard.html', {'ideas': user_ideas})

@login_required
def leaderboard(request):
    """
    Public leaderboard showing ranked ideas.
    Enforces BR-AUTH-01 for panel members.
    """
    if not EvaluationService.can_view_results(request.user):
        messages.warning(request, "Complete pending evaluations to view results.")
        return redirect('dashboard')
    
    ranked_ideas = Idea.objects.filter(
        final_score__isnull=False
    ).order_by('-final_score')
    
    return render(request, 'portal/leaderboard.html', {'ideas': ranked_ideas})

@login_required
def idea_detail(request, pk):
    """
    View details of an idea.
    """
    idea = get_object_or_404(Idea, pk=pk)
    return render(request, 'portal/idea_detail.html', {'idea': idea})

@login_required
def submit_idea(request):
    """
    View to handle new idea submission and draft creation.
    """
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        category = request.POST.get('category')
        impact = request.POST.get('impact')
        action = request.POST.get('action') # 'draft' or 'submit'
        
        try:
            if action == 'draft':
                IdeaService.create_draft(request.user, title, description, category, impact)
                messages.success(request, "Draft saved successfully.")
            else:
                idea = IdeaService.create_draft(request.user, title, description, category, impact)
                IdeaService.submit_idea(idea)
                messages.success(request, "Idea submitted successfully for review!")
            return redirect('dashboard')
        except ValidationError as e:
            messages.error(request, str(e))
            
    return render(request, 'portal/submit_idea.html')

@login_required
def evaluate_idea(request, pk):
    """
    Panel member view to evaluate an idea.
    """
    if request.user.role != User.Role.PANEL_MEMBER:
        messages.error(request, "Only panel members can evaluate ideas.")
        return redirect('dashboard')
        
    idea = get_object_or_404(Idea, pk=pk)
    
    if request.method == 'POST':
        feasibility = int(request.POST.get('feasibility'))
        impact = int(request.POST.get('impact'))
        innovation = int(request.POST.get('innovation'))
        comments = request.POST.get('comments', '')
        
        try:
            EvaluationService.submit_evaluation(
                request.user, idea, feasibility, impact, innovation, comments
            )
            messages.success(request, "Evaluation submitted successfully.")
            return redirect('dashboard')
        except ValidationError as e:
            messages.error(request, str(e))
            
    return render(request, 'portal/evaluate_idea.html', {'idea': idea})

@login_required
def admin_recognition(request):
    """
    Admin view to finalize recognition cycle.
    """
    if request.user.role != User.Role.ADMIN:
        messages.error(request, "Only admins can perform this action.")
        return redirect('dashboard')
        
    if request.method == 'POST':
        try:
            results = RecognitionService.finalize_recognition_cycle(request.user)
            messages.success(request, f"Recognition cycle finalized. {len(results)} webhooks triggered.")
            return redirect('leaderboard')
        except ValidationError as e:
            messages.error(request, str(e))
            
    return render(request, 'portal/admin_recognition.html')