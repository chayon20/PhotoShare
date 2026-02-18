# Project Structure

```
face_sorter_flask/
│
├── app.py                     # Main Flask app
├── config.py                  # Configuration (DB, upload folders, secrets)
├── run.py                     # Entry point for Flask
│
├── requirements.txt           # Python dependencies
├── models.py                  # Database models (SQLite)
├── forms.py                   # WTForms for login, registration, upload
├── utils/
│   ├── face_recognition_utils.py   # Face detection, encoding, clustering
│   ├── file_utils.py               # File handling (secure filenames, zip)
│   └── db_utils.py                 # Persistent encoding save/load
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── gallery.html
│   ├── rename_person.html
│   └── analytics.html
│
├── static/
│   ├── css/
│   │   └── styles.css
│   ├── js/
│   │   └── preview.js
│   ├── uploads/                # Original uploaded images
│   └── sorted_faces/           # Cropped faces by person
│       ├── person_1/
│       ├── person_2/
│       └── ...
│
└── instance/
    └── face_db.sqlite          # SQLite database (auto-created)
```
