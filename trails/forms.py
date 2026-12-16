from django import forms
from .models import Trail


class TrailImageWidget(forms.ClearableFileInput):
    template_name = 'django/forms/widgets/trail_image_input.html'


class TrailCreateForm(forms.ModelForm):
    class Meta:
        model = Trail
        exclude = ['created_by', 'saved_by', 'created_at']
        labels = {
            'distance_km': 'Distance (km)',
            'elevation_gain_m': 'Elevation Gain (m)',
            'elevation_loss_m': 'Elevation Loss (m)',
            'route_type': 'Route Type',
        }
        help_texts = {
            'features': 'Hold Ctrl (or Cmd) to select multiple trail features.',
            'trail_map': 'Optional map or route preview image.',
        }
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Seven Rila Lakes Loop'}),
            'start_point': forms.TextInput(attrs={'placeholder': 'e.g. Pionerska Hut'}),
            'end_point': forms.TextInput(attrs={'placeholder': 'e.g. Rila Monastery (same as start for Loop and Out-and-Back)'}),
            'distance_km': forms.NumberInput(attrs={'step': '0.1', 'placeholder': 'e.g. 12.5'}),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Trail notes, water sources, terrain...'}),
            'trail_map': TrailImageWidget(),
        }
        error_messages = {
            'name': {
                'required': 'Every trail needs a name.',
            },
            'distance_km': {
                'invalid': 'Enter a valid number for the distance.',
            },
        }

    def clean(self):
        cleaned_data = super().clean()
        route_type = cleaned_data.get('route_type')
        gain = cleaned_data.get('elevation_gain_m')
        loss = cleaned_data.get('elevation_loss_m')
        start_point = cleaned_data.get('start_point')

        if route_type == 'out_and_back' and gain and loss == 0:
            self.add_error(
                'elevation_loss_m',
                'Out & Back trails return the same way, so elevation loss should match the gain.'
            )

        if route_type in ('loop', 'out_and_back'):
            cleaned_data['end_point'] = start_point

        end_point = cleaned_data.get('end_point')
        if route_type == 'point_to_point' and not end_point:
            self.add_error('end_point', 'Point-to-point trails need an end point.')

        return cleaned_data


class TrailEditForm(TrailCreateForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['park'].disabled = True
