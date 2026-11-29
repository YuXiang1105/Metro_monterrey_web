
from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, TimeField
from wtforms.validators import DataRequired, ValidationError
from datetime import time


def estaciones_distintas(form, field):
    if form.salida.data and form.salida.data == field.data:
        raise ValidationError('La estación de salida y destino deben ser diferentes.')

def horario_valido(form, field):
    if field.data and  (time(0, 30) <= field.data <= time(5, 0)):
        raise ValidationError('El metro está cerrado a esa hora.')

#La validacion de datos es obliatorio sino a veces el usuario manda cosas raras, y es dificil debuffear
class buscarRutaOptima(FlaskForm):
    salida = StringField('Salida', validators=[DataRequired()])
    destino = StringField('Destino',validators=[DataRequired(), estaciones_distintas])
    #Se usa valor, texto mostrado
    hora = TimeField('Hora', validators=[DataRequired(), horario_valido])
    dia = SelectField('Día',choices=[('Lunes', 'Lunes'),('Martes', 'Martes'),('Miércoles', 'Miércoles'),('Jueves', 'Jueves'),
            ('Viernes', 'Viernes'),('Sábado', 'Sábado'),('Domingo', 'Domingo')],validators=[DataRequired()])