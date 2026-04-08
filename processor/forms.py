from django import forms
from .models import Execution

class UploadForm(forms.ModelForm):
    class Meta:
        model = Execution
        fields = ['input_file']