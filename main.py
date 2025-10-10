from flask import Flask, render_template_string, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_wtf import FlaskForm

from wtforms import StringField, DateField, FloatField, TextAreaField, SelectField, SubmitField
#from wtforms import StringField, DateField, FloatField, TextAreaField, SelectField, Su DateField, FloatField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Optional
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'change-this-secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

class Business(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    entity_type = db.Column(db.String(64))
    registration_number = db.Column(db.String(64))
    state = db.Column(db.String(32))
    status = db.Column(db.String(32))
    date_formed = db.Column(db.Date)
    address = db.Column(db.String(256))
    notes = db.Column(db.Text)
    owners = db.relationship('Owner', backref='business', cascade='all, delete-orphan')
    licenses = db.relationship('License', backref='business', cascade='all, delete-orphan')
    filings = db.relationship('Filing', backref='business', cascade='all, delete-orphan')

class Owner(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    business_id = db.Column(db.Integer, db.ForeignKey('business.id'), nullable=False)
    name = db.Column(db.String(128), nullable=False)
    contact = db.Column(db.String(128))
    ownership_percentage = db.Column(db.Float)
    title = db.Column(db.String(64))
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)

class License(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    business_id = db.Column(db.Integer, db.ForeignKey('business.id'), nullable=False)
    name = db.Column(db.String(128), nullable=False)
    issuing_authority = db.Column(db.String(128))
    jurisdiction = db.Column(db.String(128))
    license_number = db.Column(db.String(64))
    issued_date = db.Column(db.Date)
    expiration_date = db.Column(db.Date)
    notes = db.Column(db.Text)

class Filing(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    business_id = db.Column(db.Integer, db.ForeignKey('business.id'), nullable=False)
    filing_type = db.Column(db.String(128), nullable=False)
    jurisdiction = db.Column(db.String(128))
    due_date = db.Column(db.Date)
    status = db.Column(db.String(64))
    notes = db.Column(db.Text)

class BusinessForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    entity_type = StringField('Entity Type', validators=[Optional()])
    registration_number = StringField('Registration #', validators=[Optional()])
    state = StringField('State', validators=[Optional()])
    status = StringField('Status', validators=[Optional()])
    date_formed = DateField('Date Formed', validators=[Optional()])
    address = StringField('Address', validators=[Optional()])
    notes = TextAreaField('Notes', validators=[Optional()])
    submit = SubmitField('Save')

class OwnerForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    contact = StringField('Contact', validators=[Optional()])
    ownership_percentage = FloatField('Ownership %', validators=[Optional()])
    title = StringField('Title', validators=[Optional()])
    start_date = DateField('Start Date', validators=[Optional()])
    end_date = DateField('End Date', validators=[Optional()])
    submit = SubmitField('Save')

class LicenseForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    issuing_authority = StringField('Issuing Authority', validators=[Optional()])
    jurisdiction = StringField('Jurisdiction', validators=[Optional()])
    license_number = StringField('License #', validators=[Optional()])
    issued_date = DateField('Issued Date', validators=[Optional()])
    expiration_date = DateField('Expiration Date', validators=[Optional()])
    notes = TextAreaField('Notes', validators=[Optional()])
    submit = SubmitField('Save')

class FilingForm(FlaskForm):
    filing_type = StringField('Filing Type', validators=[DataRequired()])
    jurisdiction = StringField('Jurisdiction', validators=[Optional()])
    due_date = DateField('Due Date', validators=[Optional()])
    status = StringField('Status', validators=[Optional()])
    notes = TextAreaField('Notes', validators=[Optional()])
    submit = SubmitField('Save')

INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Businesses</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.1/dist/css/bootstrap.min.css">
</head>
<body class="p-4">
  <h1>Businesses</h1>
  <a href="{{ url_for('new_business') }}" class="btn btn-primary mb-3">Add Business</a>
  {% if businesses %}
    <table class="table table-bordered">
      <thead>
        <tr>
          <th>Name</th>
          <th>Entity Type</th>
          <th>State</th>
          <th>Status</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        {% for b in businesses %}
        <tr>
          <td>{{ b.name }}</td>
          <td>{{ b.entity_type or '' }}</td>
          <td>{{ b.state or '' }}</td>
          <td>{{ b.status or '' }}</td>
          <td><a href="{{ url_for('business_detail', business_id=b.id) }}" class="btn btn-sm btn-outline-primary">View</a></td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  {% else %}
    <p>No businesses yet.</p>
  {% endif %}
</body>
</html>"""

BUSINESS_FORM_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>New Business</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.1/dist/css/bootstrap.min.css">
</head>
<body class="p-4">
  <h1>Add Business</h1>
  <form method="post">
    {{ form.hidden_tag() }}
    <div class="mb-3">
      {{ form.name.label(class="form-label") }}
      {{ form.name(class="form-control") }}
    </div>
    <div class="mb-3">
      {{ form.entity_type.label(class="form-label") }}
      {{ form.entity_type(class="form-control") }}
    </div>
    <div class="mb-3">
      {{ form.registration_number.label(class="form-label") }}
      {{ form.registration_number(class="form-control") }}
    </div>
    <div class="mb-3">
      {{ form.state.label(class="form-label") }}
      {{ form.state(class="form-control") }}
    </div>
    <div class="mb-3">
      {{ form.status.label(class="form-label") }}
      {{ form.status(class="form-control") }}
    </div>
    <div class="mb-3">
      {{ form.date_formed.label(class="form-label") }}
      {{ form.date_formed(class="form-control") }}
    </div>
    <div class="mb-3">
      {{ form.address.label(class="form-label") }}
      {{ form.address(class="form-control") }}
    </div>
    <div class="mb-3">
      {{ form.notes.label(class="form-label") }}
      {{ form.notes(class="form-control") }}
    </div>
    {{ form.submit(class="btn btn-primary") }}
  </form>
  <a href="{{ url_for('index') }}" class="btn btn-link">Back</a>
</body>
</html>"""


BUSINESS_DETAIL_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{{ business.name }}</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.1/dist/css/bootstrap.min.css">
</head>
<body class="p-4">
  <h1>{{ business.name }}</h1>
  <p><strong>Entity Type:</strong> {{ business.entity_type or '' }}</p>
  <p><strong>State:</strong> {{ business.state or '' }}</p>
  <p><strong>Status:</strong> {{ business.status or '' }}</p>
  <p><strong>Date Formed:</strong> {{ business.date_formed or '' }}</p>
  <p><strong>Address:</strong> {{ business.address or '' }}</p>
  <p><strong>Notes:</strong> {{ business.notes or '' }}</p>

  <h2>Owners</h2>
  <ul>
    {% for o in business.owners %}
      <li>{{ o.name }} ({{ o.ownership_percentage or '' }}%)</li>
    {% endfor %}
  </ul>
  <form method="post" action="{{ url_for('add_owner', business_id=business.id) }}">
    {{ owner_form.hidden_tag() }}
    <div class="row g-3">
      <div class="col-md-4">
        {{ owner_form.name.label(class="form-label") }}
        {{ owner_form.name(class="form-control") }}
      </div>
      <div class="col-md-4">
        {{ owner_form.ownership_percentage.label(class="form-label") }}
        {{ owner_form.ownership_percentage(class="form-control") }}
      </div>
      <div class="col-md-4">
        {{ owner_form.title.label(class="form-label") }}
        {{ owner_form.title(class="form-control") }}
      </div>
    </div>
    <div class="row g-3 mt-2">
      <div class="col-md-6">
        {{ owner_form.start_date.label(class="form-label") }}
        {{ owner_form.start_date(class="form-control") }}
      </div>
      <div class="col-md-6">
        {{ owner_form.end_date.label(class="form-label") }}
        {{ owner_form.end_date(class="form-control") }}
      </div>
    </div>
    <button type="submit" class="btn btn-primary mt-3">Add Owner</button>
  </form>

  <h2 class="mt-4">Licenses</h2>
  <ul>
    {% for lic in business.licenses %}
      <li>{{ lic.name }} ({{ lic.jurisdiction or '' }})</li>
    {% endfor %}
  </ul>
  <form method="post" action="{{ url_for('add_license', business_id=business.id) }}">
    {{ license_form.hidden_tag() }}
    <div class="row g-3">
      <div class="col-md-4">
        {{ license_form.name.label(class="form-label") }}
        {{ license_form.name(class="form-control") }}
      </div>
      <div class="col-md-4">
        {{ license_form.jurisdiction.label(class="form-label") }}
        {{ license_form.jurisdiction(class="form-control") }}
      </div>
      <div class="col-md-4">
        {{ license_form.license_number.label(class="form-label") }}
        {{ license_form.license_number(class="form-control") }}
      </div>
    </div>
    <div class="row g-3 mt-2">
      <div class="col-md-6">
        {{ license_form.issued_date.label(class="form-label") }}
        {{ license_form.issued_date(class="form-control") }}
      </div>
      <div class="col-md-6">
        {{ license_form.expiration_date.label(class="form-label") }}
        {{ license_form.expiration_date(class="form-control") }}
      </div>
    </div>
    <button type="submit" class="btn btn-primary mt-3">Add License</button>
  </form>

  <h2 class="mt-4">Filings</h2>
  <ul>
    {% for f in business.filings %}
      <li>{{ f.filing_type }} ({{ f.status or '' }})</li>
    {% endfor %}
  </ul>
  <form method="post" action="{{ url_for('add_filing', business_id=business.id) }}">
    {{ filing_form.hidden_tag() }}
    <div class="row g-3">
      <div class="col-md-4">
        {{ filing_form.filing_type.label(class="form-label") }}
        {{ filing_form.filing_type(class="form-control") }}
      </div>
      <div class="col-md-4">
        {{ filing_form.jurisdiction.label(class="form-label") }}
        {{ filing_form.jurisdiction(class="form-control") }}
      </div>
      <div class="col-md-4">
        {{ filing_form.due_date.label(class="form-label") }}
        {{ filing_form.due_date(class="form-control") }}
      </div>
    </div>
    <div class="row g-3 mt-2">
      <div class="col-md-6">
        {{ filing_form.status.label(class="form-label") }}
        {{ filing_form.status(class="form-control") }}
      </div>
    </div>
    <button type="submit" class="btn btn-primary mt-3">Add Filing</button>
  </form>

  <a href="{{ url_for('index') }}" class="btn btn-link mt-4">Back to List</a>
</body>
</html>"""

@app.route('/')
def index():
    businesses = Business.query.order_by(Business.name).all()
    return render_template_string(INDEX_TEMPLATE, businesses=businesses)

@app.route('/business/new', methods=['GET', 'POST'])
def new_business():
    form = BusinessForm()
    if form.validate_on_submit():
        business = Business(
            name=form.name.data,
            entity_type=form.entity_type.data,
            registration_number=form.registration_number.data,
            state=form.state.data,
            status=form.status.data,
            date_formed=form.date_formed.data,
            address=form.address.data,
            notes=form.notes.data
        )
        db.session.add(business)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template_string(BUSINESS_FORM_TEMPLATE, form=form)

@app.route('/business/<int:business_id>')
def business_detail(business_id):
    business = Business.query.get_or_404(business_id)
    owner_form = OwnerForm()
    license_form = LicenseForm()
    filing_form = FilingForm()
    return render_template_string(BUSINESS_DETAIL_TEMPLATE, business=business,
                                  owner_form=owner_form, license_form=license_form, filing_form=filing_form)

@app.route('/business/<int:business_id>/owner/new', methods=['POST'])
def add_owner(business_id):
    business = Business.query.get_or_404(business_id)
    form = OwnerForm()
    if form.validate_on_submit():
        owner = Owner(
            name=form.name.data,
            contact=form.contact.data,
            ownership_percentage=form.ownership_percentage.data,
            title=form.title.data,
            start_date=form.start_date.data,
            end_date=form.end_date.data,
            business=business
        )
        db.session.add(owner)
        db.session.commit()
    return redirect(url_for('business_detail', business_id=business_id))

@app.route('/business/<int:business_id>/license/new', methods=['POST'])
def add_license(business_id):
    business = Business.query.get_or_404(business_id)
    form = LicenseForm()
    if form.validate_on_submit():
        lic = License(
            name=form.name.data,
            issuing_authority=form.issuing_authority.data,
            jurisdiction=form.jurisdiction.data,
            license_number=form.license_number.data,
            issued_date=form.issued_date.data,
            expiration_date=form.expiration_date.data,
            notes=form.notes.data,
            business=business
        )
        db.session.add(lic)
        db.session.commit()
    return redirect(url_for('business_detail', business_id=business_id))

@app.route('/business/<int:business_id>/filing/new', methods=['POST'])
def add_filing(business_id):
    business = Business.query.get_or_404(business_id)
    form = FilingForm()
    if form.validate_on_submit():
        filing = Filing(
            filing_type=form.filing_type.data,
            jurisdiction=form.jurisdiction.data,
            due_date=form.due_date.data,
            status=form.status.data,
            notes=form.notes.data,
            business=business
        )
        db.session.add(filing)
        db.session.commit()
    return redirect(url_for('business_detail', business_id=business_id))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
