from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, SelectField, RadioField, TextAreaField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, Length


class AstronautForm(FlaskForm):
    surname = StringField('Фамилия', validators=[DataRequired()])
    name = StringField('Имя', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    education = SelectField('Образование', choices=[
        ('', 'Выберите образование'),
        ('secondary', 'Среднее'),
        ('higher', 'Высшее'),
        ('phd', 'Аспирантура/Докторантура')
    ], validators=[DataRequired()])

    profession = SelectField('Основная профессия', choices=[
        ('', 'Выберите профессию'),
        ('research_engineer', 'Инженер-исследователь'),
        ('pilot', 'Пилот'),
        ('builder', 'Строитель'),
        ('exobiologist', 'Экзобиолог'),
        ('doctor', 'Врач'),
        ('terraformer', 'Инженер по терраформированию'),
        ('climatologist', 'Климатолог'),
        ('radiation_specialist', 'Специалист по радиационной защите'),
        ('astrogeologist', 'Астрогеолог'),
        ('glaciologist', 'Гляциолог'),
        ('life_support', 'Инженер жизнеобеспечения'),
        ('meteorologist', 'Метеоролог'),
        ('rover_operator', 'Оператор марсохода'),
        ('cyberengineer', 'Киберинженер'),
        ('navigator', 'Штурман'),
        ('drone_pilot', 'Пилот дронов')
    ], validators=[DataRequired()])

    gender = RadioField('Пол', choices=[
        ('male', 'Мужской'),
        ('female', 'Женский')
    ], validators=[DataRequired()])

    motivation = TextAreaField('Мотивация', validators=[DataRequired(), Length(min=10, max=500)])
    stay_on_mars = BooleanField('Готовы ли остаться на Марсе?')
    photo = FileField('Фото', validators=[
        FileAllowed(['jpg', 'jpeg', 'png', 'gif'], 'Только изображения!')
    ])

    submit = SubmitField('Отправить заявку')