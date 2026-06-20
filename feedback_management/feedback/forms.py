from django import forms

from .models import Feedback


class FeedbackForm(forms.ModelForm):
    """Public-facing form used by anyone submitting feedback."""

    rating = forms.ChoiceField(
        choices=[(i, str(i)) for i in range(1, 6)],
        widget=forms.RadioSelect,
        label="How would you rate your experience?",
    )

    class Meta:
        model = Feedback
        fields = ["name", "email", "category", "subject", "message", "rating"]
        widgets = {
            "name": forms.TextInput(
                attrs={"placeholder": "Jane Doe", "autocomplete": "name"}
            ),
            "email": forms.EmailInput(
                attrs={"placeholder": "[email protected]", "autocomplete": "email"}
            ),
            "subject": forms.TextInput(
                attrs={"placeholder": "Sum it up in a few words"}
            ),
            "message": forms.Textarea(
                attrs={"placeholder": "Tell us what happened, in detail...", "rows": 6}
            ),
        }


class FeedbackResponseForm(forms.ModelForm):
    """Staff-facing form for triaging a ticket and writing a response."""

    class Meta:
        model = Feedback
        fields = ["status", "admin_response"]
        widgets = {
            "admin_response": forms.Textarea(
                attrs={"rows": 5, "placeholder": "Write a response for the record..."}
            ),
        }


class FeedbackFilterForm(forms.Form):
    """Search and filter controls for the ticket list."""

    q = forms.CharField(required=False, label="Search")
    category = forms.ChoiceField(
        required=False,
        choices=[("", "All categories")] + list(Feedback.Category.choices),
    )
    status = forms.ChoiceField(
        required=False,
        choices=[("", "All statuses")] + list(Feedback.Status.choices),
    )
    rating = forms.ChoiceField(
        required=False,
        choices=[("", "Any rating")] + [(i, f"{i} star{'s' if i != 1 else ''}") for i in range(1, 6)],
    )
