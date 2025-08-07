from flask import Flask, render_template, redirect, url_for
from flask_bootstrap import Bootstrap5
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, URLField, TimeField, SelectField
from wtforms.validators import DataRequired, URL
import csv

app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
bootstrap = Bootstrap5(app)


class CafeForm(FlaskForm):
    cafe = StringField('Cafe name', validators=[DataRequired()])
    location = URLField('Cafe Location in Gmap (URL)', validators=[URL(require_tld=True)])
    open_time = TimeField('Opening time eg:08:00AM ', validators=[DataRequired()])
    close_time = TimeField('Closing time eg:10:00PM', validators=[DataRequired()])
    coffee_r = SelectField('☕Coffee Rating',
                           choices=[(1, '☕'), (2, 2 * '☕'), (3, 3 * '☕'), (4, 4 * '☕'), (5, 5 * '☕')])
    Wifi_r = SelectField('💪Wifi Rating',
                         choices=[(0, '✘'), (1, '💪'), (2, 2 * '💪'), (3, 3 * '💪'), (4, 4 * '💪'), (5, 5 * '💪')])
    Power_r = SelectField('🔌Power Rating',
                          choices=[(0, '✘'), (1, '🔌'), (2, 2 * '🔌'), (3, 3 * '🔌'), (4, 4 * '🔌'), (5, 5 * '🔌')])
    submit = SubmitField('Submit')

# all Flask routes below
@app.route("/")
def home():
    return render_template("index.html")


@app.route('/add', methods=['GET', 'POST'])
def add_cafe():
    form = CafeForm()
    if form.validate_on_submit():
        coffee_label = get_label(form.coffee_r.choices, form.coffee_r.data)
        wifi_label = get_label(form.Wifi_r.choices, form.Wifi_r.data)
        power_label = get_label(form.Power_r.choices, form.Power_r.data)
        with open("cafe-data.csv", "a", newline='', encoding='utf-8') as d:
            csv_writer = csv.writer(d)
            csv_writer.writerow([
                form.cafe.data,
                form.location.data,
                form.open_time.data.strftime("%I:%M%p"),
                form.close_time.data.strftime("%I:%M%p"),
                coffee_label,
                wifi_label,
                power_label
            ])
        return redirect(url_for('cafes'))
    return render_template('add.html', form=form)


def get_label(choices, selected_value):
    for value, label in choices:
        if str(value) == str(selected_value):
            return label
    return ''


@app.route('/cafes')
def cafes():
    with open('cafe-data.csv', newline='', encoding='utf-8') as csv_file:
        csv_data = csv.reader(csv_file, delimiter=',')
        list_of_rows = []
        for row in csv_data:
            list_of_rows.append(row)
    return render_template('cafes.html', cafes=list_of_rows)


if __name__ == '__main__':
    app.run(debug=True)
