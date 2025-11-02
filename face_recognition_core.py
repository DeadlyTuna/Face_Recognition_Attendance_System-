import cv2
import numpy as np
import os
from datetime import datetime
import pickle

class FaceAttendanceSystem:
    def __init__(self):
        self.known_faces = []
        self.known_names = []
        self.attendance_log = []
        self.encodings_file = "data/face_encodings.pkl"
        self.attendance_file = "data/attendance.csv"
        
        os.makedirs("data", exist_ok=True)
        
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.recognizer = cv2.face.LBPHFaceRecognizer_create()
        
        self.load_encodings()
        
    def load_encodings(self):
        if os.path.exists(self.encodings_file):
            with open(self.encodings_file, 'rb') as f:
                data = pickle.load(f)
                self.known_faces = data['encodings']
                self.known_names = data['names']
                if len(self.known_faces) > 0:
                    labels = list(range(len(self.known_faces)))
                    self.recognizer.train(self.known_faces, np.array(labels))
            return len(self.known_names)
        return 0
    
    def save_encodings(self):
        data = {'encodings': self.known_faces, 'names': self.known_names}
        with open(self.encodings_file, 'wb') as f:
            pickle.dump(data, f)
    
    def register_face_from_frame(self, frame, name):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
        
        if len(faces) == 0:
            return False, "No face detected"
        elif len(faces) > 1:
            return False, "Multiple faces detected"
        
        x, y, w, h = faces[0]
        face_roi = gray[y:y+h, x:x+w]
        face_roi = cv2.resize(face_roi, (200, 200))
        
        self.known_faces.append(face_roi)
        self.known_names.append(name)
        
        labels = list(range(len(self.known_faces)))
        self.recognizer.train(self.known_faces, np.array(labels))
        
        self.save_encodings()
        return True, "Face registered successfully"
    
    def mark_attendance(self, name):
        now = datetime.now()
        date_str = now.strftime("%Y-%m-%d")
        time_str = now.strftime("%H:%M:%S")
        
        for entry in self.attendance_log:
            if entry['name'] == name and entry['date'] == date_str:
                return False
        
        entry = {'name': name, 'date': date_str, 'time': time_str}
        self.attendance_log.append(entry)
        
        with open(self.attendance_file, 'a') as f:
            f.write(f"{name},{date_str},{time_str}\n")
        
        return True
    
    def recognize_faces_in_frame(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
        
        results = []
        
        for (x, y, w, h) in faces:
            face_roi = gray[y:y+h, x:x+w]
            face_roi = cv2.resize(face_roi, (200, 200))
            
            name = "Unknown"
            
            if len(self.known_faces) > 0:
                label, confidence = self.recognizer.predict(face_roi)
                
                if confidence < 80:
                    name = self.known_names[label]
            
            results.append({'name': name, 'location': (x, y, x+w, y+h)})
        
        return results
    
    def get_attendance_records(self):
        if not os.path.exists(self.attendance_file):
            return []
        
        records = []
        with open(self.attendance_file, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 3:
                    records.append({'name': parts[0], 'date': parts[1], 'time': parts[2]})
        return records
    
    def get_registered_names(self):
        return self.known_names.copy()
    
    def delete_person(self, name):
        if name in self.known_names:
            idx = self.known_names.index(name)
            del self.known_names[idx]
            del self.known_faces[idx]
            
            if len(self.known_faces) > 0:
                labels = list(range(len(self.known_faces)))
                self.recognizer = cv2.face.LBPHFaceRecognizer_create()
                self.recognizer.train(self.known_faces, np.array(labels))
            
            self.save_encodings()
            return True
        return False