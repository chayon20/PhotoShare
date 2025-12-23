from flask import Flask, render_template, redirect, url_for, flash, request, send_file
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from flask_bcrypt import Bcrypt
from zipfile import ZipFile
import os

from config import Config
from models import db, User, Face
from forms import RegistrationForm, LoginForm, UploadForm
from utils.file_utils import allowed_file, save_file, make_dir_if_not_exists, zip_folder
from utils.face_recognition_utils import detect_faces, crop_and_save_faces, cluster_faces

# ---------------- Flask App ----------------
app = Flask(__name__)
app.config.from_object(Config)

# ---------------- Database ----------------
db.init_app(app)

# ---------------- Security ----------------
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

# ---------------- Login Loader ----------------
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ---------------- Routes ----------------

@app.route('/')
def index():
    return render_template('index.html')

# ---------- Registration ----------
@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user = User(username=form.username.data, email=form.email.data, password=hashed_password)
        db.session.add(user)
        db.session.commit()
        flash('Account created successfully! Please login.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)

# ---------- Login ----------
@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user)
            flash('Logged in successfully.', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Login unsuccessful. Check email and password.', 'danger')
    return render_template('login.html', form=form)

# ---------- Logout ----------
@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

# ---------- Dashboard ----------
@app.route('/dashboard', methods=['GET', 'POST'])
@login_required
def dashboard():
    form = UploadForm()
    if form.validate_on_submit():
        files = form.photos.data
        user_folder = os.path.join(app.config['UPLOAD_FOLDER'], str(current_user.id))
        make_dir_if_not_exists(user_folder)

        all_encodings = []
        for file in files:
            if allowed_file(file.filename, app.config['ALLOWED_EXTENSIONS']):
                file_path = save_file(file, user_folder)
                face_locations, face_encodings, rgb_image = detect_faces(file_path)

                if len(face_locations) == 0:
                    flash(f'No faces detected in {file.filename}', 'warning')
                    continue

                # Use clustering or assign person_n
                labels = cluster_faces(face_encodings, eps=app.config['FACE_TOLERANCE'], min_samples=1)
                for i, encoding in enumerate(face_encodings):
                    person_name = f"person_{labels[i]+1}"
                    saved_paths = crop_and_save_faces([face_locations[i]], rgb_image, app.config['SORTED_FOLDER'], person_name)

                    # Save to DB
                    face_entry = Face(person_name=person_name, image_path=saved_paths[0], encoding=encoding, user_id=current_user.id)
                    db.session.add(face_entry)
                    all_encodings.append(encoding)

        db.session.commit()
        flash(f'{len(all_encodings)} faces processed and saved!', 'success')
        return redirect(url_for('dashboard'))

    # Load user's gallery
    user_faces = Face.query.filter_by(user_id=current_user.id).all()
    persons = {}
    for face in user_faces:
        if face.person_name not in persons:
            persons[face.person_name] = []
        persons[face.person_name].append(face.image_path)

    return render_template('dashboard.html', form=form, persons=persons)

# ---------- Rename Person ----------
@app.route('/rename/<person_name>', methods=['GET', 'POST'])
@login_required
def rename_person(person_name):
    if request.method == 'POST':
        new_name = request.form.get('new_name')
        if new_name:
            faces = Face.query.filter_by(user_id=current_user.id, person_name=person_name).all()
            for face in faces:
                face.person_name = new_name
            db.session.commit()
            flash(f'{person_name} renamed to {new_name} successfully.', 'success')
            return redirect(url_for('dashboard'))
    return render_template('rename_person.html', person_name=person_name)

# ---------- Download ZIP ----------
@app.route('/download/<person_name>')
@login_required
def download_person(person_name):
    faces = Face.query.filter_by(user_id=current_user.id, person_name=person_name).all()
    if not faces:
        flash('No images found for this person.', 'danger')
        return redirect(url_for('dashboard'))

    zip_path = os.path.join('static', f'{person_name}.zip')
    make_dir_if_not_exists('static')
    with ZipFile(zip_path, 'w') as zipf:
        for face in faces:
            zipf.write(face.image_path, arcname=os.path.basename(face.image_path))
    return send_file(zip_path, as_attachment=True)

# ---------- Analytics ----------
@app.route('/analytics')
@login_required
def analytics():
    total_images = Face.query.filter_by(user_id=current_user.id).count()
    unique_people = db.session.query(Face.person_name).filter_by(user_id=current_user.id).distinct().count()
    return render_template('analytics.html', total_images=total_images, unique_people=unique_people)

# ---------- Gallery ----------
@app.route('/gallery')
@login_required
def gallery():
    user_faces = Face.query.filter_by(user_id=current_user.id).all()
    persons = {}
    for face in user_faces:
        if face.person_name not in persons:
            persons[face.person_name] = []
        persons[face.person_name].append(face.image_path)
    return render_template('gallery.html', persons=persons)

# ---------------- Run ----------------
if __name__ == '__main__':
    app.run(debug=True)
