import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Ensure necessary directories exist
INSTANCE_FOLDER = os.path.join(BASE_DIR, 'instance')
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static/uploads')
SORTED_FOLDER = os.path.join(BASE_DIR, 'static/sorted_faces')

for folder in [INSTANCE_FOLDER, UPLOAD_FOLDER, SORTED_FOLDER]:
    if not os.path.exists(folder):
        os.makedirs(folder)

class Config:
    SECRET_KEY = 'your_secret_key_here'
    
    # SQLite database path (absolute path)
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(INSTANCE_FOLDER, 'face_db.sqlite')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # File upload paths
    UPLOAD_FOLDER = UPLOAD_FOLDER
    SORTED_FOLDER = SORTED_FOLDER

    # Allowed image extensions
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

    # Face recognition tolerance
    FACE_TOLERANCE = 0.5  # Distance threshold for recognizing the same person
