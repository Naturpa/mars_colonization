from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, DateTimeField, BooleanField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, NumberRange
from wtforms.fields import DateField

class JobForm(FlaskForm):
    job = TextAreaField('Описание работы', validators=[DataRequired()])
    work_size = IntegerField('Объем работы (часы)', validators=[DataRequired(), NumberRange(min=1)])
    collaborators = StringField('Участники (ID через запятую)')
    start_date = DateField('Дата начала', format='%Y-%m-%d')
    end_date = DateField('Дата окончания', format='%Y-%m-%d')
    is_finished = BooleanField('Завершено')
    submit = SubmitField('Сохранить')