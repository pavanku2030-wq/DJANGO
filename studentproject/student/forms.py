from django.forms import ModelForm
from .models import ExamFee

class ExamFeeForm(ModelForm):
    class Meta:
        model = ExamFee
        fields = ['name', 'usn', 'sem', 'exam_fee_status']