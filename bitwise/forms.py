from django import forms

class InputForm(forms.Form):
    a = forms.FloatField(label='Add value to A: ')
    b = forms.FloatField(label='Add value to B: ')
    c = forms.FloatField(label='Add value to C: ')
    d = forms.FloatField(label='Add value to D: ')
    e = forms.FloatField(label='Add value to E: ')

