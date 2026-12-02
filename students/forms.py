
from django import forms


class StudentForm(forms.Form):
    student_name = forms.CharField(
        label="Student Name",
        max_length=100
    )

    student_id = forms.CharField(
        label="Student ID",
        max_length=30
    )

    major = forms.ChoiceField(
        label="Major",
        choices=[
            ("Data Analytics", "Data Analytics"),
            ("Computer Science", "Computer Science"),
            ("Software Development", "Software Development"),
            ("Business", "Business"),
            ("Other", "Other")
        ]
    )

    class_standing = forms.ChoiceField(
        label="Class Standing",
        choices=[
            ("Freshman", "Freshman"),
            ("Sophomore", "Sophomore"),
            ("Junior", "Junior"),
            ("Senior", "Senior")
        ],
        widget=forms.RadioSelect
    )

    programming_languages = forms.MultipleChoiceField(
        label="Programming Languages Known",
        choices=[
            ("Python", "Python"),
            ("Java", "Java"),
            ("JavaScript", "JavaScript"),
            ("C++", "C++"),
            ("SQL", "SQL")
        ],
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    graduation_year = forms.IntegerField(
        label="Expected Graduation Year",
        widget=forms.NumberInput
    )

    comments = forms.CharField(
        label="Comments",
        widget=forms.Textarea(attrs={"rows": 4}),
        required=False
    )
