from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'publication_date', 'cover_image']
        labels = {
            'title': 'タイトル',
            'author': '著者',
            'publication_date': '出版日',
            'cover_image': '表紙画像',
        }
        widgets = {
            'publication_date': forms.DateInput(attrs={'type': 'date'})
        }
        error_messages = {
            'title': {
                'max_length': '「タイトル」は20文字以内で入力してください!',
                'required': '「タイトル」を入力してください!',
            },
            'author': {
                'mak_length': '「著者名は10文字以内で入力してください!',
                'required': '「著者名を入力してください!',
            }
        }

    # タイトルのバリデーション
    def clean_title(self):
        title = self.cleaned_data.get('title')
        if '盗作' in title:
            raise forms.ValidationError("タイトルに'盗作'を含めることはできません。")
        return title

    # フォーム全体のバリデーション
    def clean(self):
        cleaned_data = super().clean()
        title = cleaned_data.get('title')
        author = cleaned_data.get('author')

        if title == author:
            raise forms.ValidationError('タイトルと著者名は同じにできません。')
        return cleaned_data