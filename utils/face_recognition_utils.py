import face_recognition
import cv2
import numpy as np
from sklearn.cluster import DBSCAN

def detect_faces(image_path):
    image = cv2.imread(image_path)
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    face_locations = face_recognition.face_locations(rgb_image)
    face_encodings = face_recognition.face_encodings(rgb_image, face_locations)
    return face_locations, face_encodings, rgb_image

def crop_and_save_faces(face_locations, rgb_image, sorted_folder, person_name):
    import os
    from utils.file_utils import make_dir_if_not_exists, save_file
    make_dir_if_not_exists(os.path.join(sorted_folder, person_name))
    saved_paths = []
    for i, (top, right, bottom, left) in enumerate(face_locations):
        face_image = rgb_image[top:bottom, left:right]
        filename = f"{person_name}_{i}.jpg"
        path = os.path.join(sorted_folder, person_name, filename)
        cv2.imwrite(path, cv2.cvtColor(face_image, cv2.COLOR_RGB2BGR))
        saved_paths.append(path)
    return saved_paths

def cluster_faces(encodings, eps=0.5, min_samples=2):
    clustering = DBSCAN(eps=eps, min_samples=min_samples, metric='euclidean')
    labels = clustering.fit_predict(encodings)
    return labels
