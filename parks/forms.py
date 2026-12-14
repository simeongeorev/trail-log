from django import forms
from .models import NationalPark


class NationalParkForm(forms.ModelForm):
    class Meta:
        model = NationalPark
        fields = ['name', 'region', 'established_year', 'area_sq_km', 'description', 'cover_image']
        labels = {
            'name': 'Park Name',
            'region': 'Mountain Range / Region',
            'established_year': 'Year Established',
            'area_sq_km': 'Area (square km)',
        }
        help_texts = {
            'established_year': 'Must be 1872 or later.',
            'area_sq_km': 'Approximate total protected area.',
        }
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Rila National Park'}),
            'region': forms.TextInput(attrs={'placeholder': 'e.g. Rila Mountains'}),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Short overview of the park...'}),
        }
        error_messages = {
            'name': {
                'unique': 'A park with this name already exists in TrailLog.',
                'required': 'Please enter the park name.',
            }
        }

    def clean_area_sq_km(self):
        area = self.cleaned_data.get('area_sq_km')
        if area is not None and area == 0:
            raise forms.ValidationError("Area can't be 0 square km.")
        return area


class NationalParkEditForm(NationalParkForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['established_year'].disabled = True