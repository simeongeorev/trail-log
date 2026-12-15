from datetime import date
from django import forms
from .models import ConditionReport, TrailReview


class ConditionReportForm(forms.ModelForm):
    class Meta:
        model = ConditionReport
        exclude = ['trail', 'author', 'reported_at']
        labels = {
            'status': 'Trail Status',
            'notes': 'What did you see on the trail?',
            'photo': 'Conditions Photo (optional)',
        }
        help_texts = {
            'notes': 'Mention if there\'s mud, snow, fallen trees, closures, etc.',
        }
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 3, 'placeholder': 'e.g. Icy on the ridge...'}),
        }
        error_messages = {
            'notes': {
                'required': 'Please add a short note about the trail condition.',
            }
        }


class TrailReviewForm(forms.ModelForm):
    class Meta:
        model = TrailReview
        exclude = ['trail', 'author', 'created_at']
        labels = {
            'rating': 'Rating (1 to 5)',
            'comment': 'Your Review',
            'hiked_on': 'Date Hiked',
        }
        widgets = {
            'rating': forms.NumberInput(attrs={'min': 1, 'max': 5}),
            'hiked_on': forms.DateInput(attrs={'type': 'date'}),
            'comment': forms.Textarea(attrs={'rows': 3, 'placeholder': 'How was the hike?'}),
        }
        error_messages = {
            'comment': {
                'required': 'Please write a short review before submitting.',
            }
        }

    def clean_hiked_on(self):
        hiked_on = self.cleaned_data.get('hiked_on')
        if hiked_on and hiked_on > date.today():
            raise forms.ValidationError("You can't review a hike from the future.")
        return hiked_on
