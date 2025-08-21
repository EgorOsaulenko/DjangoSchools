from django import forms


class SubjectForm(forms.Form):
    name = forms.CharField(
        label='Назва предмета',
        widget=forms.TextInput(attrs={class 'form-control', 'placeholder': 'Введіть назву предмета'})
  