from django import forms

from .models import Food, Comment, Reservation

class FoodForm(forms.ModelForm):
    class Meta:
        model = Food
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'ingredients': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
        }
        labels = {
            'name': 'Taom nomi',
            'price': 'Narxi',
            'ingredients': 'Tarkibi',
            'description': 'Tavsifi',
            'image': 'Rasmi',
            'category': 'Kategoriya'
        }

    def clean_price(self):
        price = self.cleaned_data['price']
        if price <= 0:
            raise forms.ValidationError("Narx 0 dan katta bo'lishi kerak")
        return price

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Izoh yozing!!!'
            })
        }

class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation

        fields = (
            'full_name',
            'phone',
            'date',
            'time',
            'people_count'
        )
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'people_count': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
        }