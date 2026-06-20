from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Avg, Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import FeedbackFilterForm, FeedbackForm, FeedbackResponseForm
from .models import Feedback


def submit_feedback(request):
    """Public page where anyone can drop a piece of feedback in the box."""
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save()
            return redirect("feedback:thank_you", pk=feedback.pk)
    else:
        form = FeedbackForm()
    return render(request, "feedback/submit.html", {"form": form})


def thank_you(request, pk):
    feedback = get_object_or_404(Feedback, pk=pk)
    return render(request, "feedback/thank_you.html", {"feedback": feedback})


@login_required
def dashboard(request):
    """Overview stats for the staff control desk."""
    tickets = Feedback.objects.all()
    total = tickets.count()
    avg_rating = tickets.aggregate(avg=Avg("rating"))["avg"] or 0

    by_status = list(
        tickets.values("status").annotate(count=Count("id")).order_by("status")
    )
    by_category = list(
        tickets.values("category").annotate(count=Count("id")).order_by("-count")
    )
    status_labels = dict(Feedback.Status.choices)
    category_labels = dict(Feedback.Category.choices)
    for row in by_status:
        row["label"] = status_labels.get(row["status"], row["status"])
        row["pct"] = round((row["count"] / total) * 100, 1) if total else 0
    for row in by_category:
        row["label"] = category_labels.get(row["category"], row["category"])
        row["pct"] = round((row["count"] / total) * 100, 1) if total else 0

    rating_breakdown = [
        {
            "label": f"{i} star{'s' if i != 1 else ''}",
            "count": tickets.filter(rating=i).count(),
        }
        for i in range(5, 0, -1)
    ]
    for row in rating_breakdown:
        row["pct"] = round((row["count"] / total) * 100, 1) if total else 0

    context = {
        "total": total,
        "avg_rating": round(avg_rating, 2),
        "new_count": tickets.filter(status=Feedback.Status.NEW).count(),
        "in_progress_count": tickets.filter(status=Feedback.Status.IN_PROGRESS).count(),
        "resolved_count": tickets.filter(status=Feedback.Status.RESOLVED).count(),
        "by_status": by_status,
        "by_category": by_category,
        "rating_breakdown": rating_breakdown,
        "recent": tickets[:6],
    }
    return render(request, "feedback/dashboard.html", context)


@login_required
def feedback_list(request):
    """Searchable, filterable list of every ticket."""
    filter_form = FeedbackFilterForm(request.GET or None)
    tickets = Feedback.objects.all()

    if filter_form.is_valid():
        q = filter_form.cleaned_data.get("q")
        category = filter_form.cleaned_data.get("category")
        status = filter_form.cleaned_data.get("status")
        rating = filter_form.cleaned_data.get("rating")

        if q:
            tickets = tickets.filter(
                Q(name__icontains=q)
                | Q(email__icontains=q)
                | Q(subject__icontains=q)
                | Q(message__icontains=q)
            )
        if category:
            tickets = tickets.filter(category=category)
        if status:
            tickets = tickets.filter(status=status)
        if rating:
            tickets = tickets.filter(rating=rating)

    paginator = Paginator(tickets, 8)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "filter_form": filter_form,
        "page_obj": page_obj,
        "total_matching": tickets.count(),
    }
    return render(request, "feedback/feedback_list.html", context)


@login_required
def feedback_detail(request, pk):
    feedback = get_object_or_404(Feedback, pk=pk)
    return render(request, "feedback/feedback_detail.html", {"feedback": feedback})


@login_required
def feedback_edit(request, pk):
    """Triage a ticket: change its status and write a response."""
    feedback = get_object_or_404(Feedback, pk=pk)
    if request.method == "POST":
        form = FeedbackResponseForm(request.POST, instance=feedback)
        if form.is_valid():
            form.save()
            messages.success(request, f"Ticket {feedback.ticket_id} updated.")
            return redirect("feedback:detail", pk=feedback.pk)
    else:
        form = FeedbackResponseForm(instance=feedback)
    return render(
        request, "feedback/feedback_form.html", {"form": form, "feedback": feedback}
    )


@login_required
def feedback_delete(request, pk):
    feedback = get_object_or_404(Feedback, pk=pk)
    if request.method == "POST":
        ticket_id = feedback.ticket_id
        feedback.delete()
        messages.success(request, f"Ticket {ticket_id} was deleted.")
        return redirect("feedback:list")
    return render(
        request, "feedback/feedback_confirm_delete.html", {"feedback": feedback}
    )
