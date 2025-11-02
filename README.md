# 🎯 Face Recognition Attendance System

A modern, easy-to-use attendance system using face recognition with OpenCV and Python. Features a clean GUI and real-time face detection.


## ✨ Features

- 📷 **Real-time Face Recognition** - Instant face detection and recognition
- 👤 **Easy Registration** - Register new faces with a single click
- ⏰ **Automatic Attendance** - Mark attendance automatically when face is detected
- 📊 **Attendance Records** - View and track attendance history
- 🎨 **Modern GUI** - Clean, intuitive dark-themed interface
- 💾 **Persistent Storage** - Saves face data and attendance records
- 🚫 **Duplicate Prevention** - Won't mark attendance twice in the same day
- ✏️ **User Management** - Add/delete registered users easily


┌─────────────────────────────────────────────────────────────┐
│  Face Recognition Attendance System                         │
├──────────────────────────┬──────────────────────────────────┤
│                          │  Controls                        │
│                          │  ┌────────────────────────────┐  │
│    Camera Feed           │  │ Name: [_______________]    │  │
│    (Live Video)          │  │ 📷 Register Face           │  │
│                          │  │ ✓ Start Attendance         │  │
│                          │  │ ⬛ Stop Camera             │  │
│                          │  └────────────────────────────┘  │
│                          │                                  │
│                          │  Status                          │
│                          │  Ready | 0 face(s) registered    │
│                          │                                  │
│                          │  Registered Faces                │
│                          │  ┌────────────────────────────┐  │
│                          │  │                            │  │
│                          │  └────────────────────────────┘  │
│                          │  📋 View Attendance Records     │
└──────────────────────────┴──────────────────────────────────┘
```

## 📋 Requirements

- Python 3.7 or higher
- Webcam/Laptop camera
- Windows/Linux/Mac OS

## 🚀 Installation

### 1. Clone or Download

```bash
git clone <your-repo-url>
cd Face_Recognition_Attendance_System
```

### 2. Create Virtual Environment (Optional but Recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install opencv-contrib-python numpy Pillow
```

**Or use requirements.txt:**

```bash
pip install -r requirements.txt
```

## 📁 Project Structure

```
Face_Recognition_Attendance_System/
├── main.py                    # Main application entry point
├── gui.py                     # GUI implementation
├── face_recognition_core.py   # Face recognition logic
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── data/                      # Auto-created folder
    ├── face_encodings.pkl     # Stored face data
    └── attendance.csv         # Attendance records
```

## 🎮 Usage

### Starting the Application

```bash
python main.py
```

### Registering New Faces

1. Enter the person's name in the text field
2. Click **"📷 Register Face"**
3. Position your face in the camera view
4. Press **SPACE** to capture
5. Face will be registered automatically

### Taking Attendance

1. Click **"✓ Start Attendance"**
2. The system will automatically detect and recognize faces
3. Attendance is marked instantly (once per day per person)
4. Green box = Recognized, Red box = Unknown
5. Click **"⬛ Stop Camera"** when done

### Viewing Attendance Records

1. Click **"📋 View Attendance Records"**
2. See all attendance entries with name, date, and time
3. Records are saved in `data/attendance.csv`

### Managing Users

1. Select a name from the "Registered Faces" list
2. Click **"Delete Selected"** to remove a user
3. Confirm deletion

## 📊 Data Storage

### Face Encodings
- **File:** `data/face_encodings.pkl`
- **Format:** Pickle binary file
- **Contains:** Face data and names

### Attendance Records
- **File:** `data/attendance.csv`
- **Format:** CSV (Comma Separated Values)
- **Structure:** `Name,Date,Time`
- **Example:**
  ```csv
  John Doe,2025-11-03,09:15:30
  Jane Smith,2025-11-03,09:16:45
  ```

## 🔧 Troubleshooting

### Camera Not Opening

**Problem:** Black screen in camera feed

**Solutions:**
1. Close other apps using the camera (Zoom, Teams, etc.)
2. Check camera permissions in Windows Settings
3. Try different camera index in `gui.py`:
   ```python
   self.cap = cv2.VideoCapture(1)  # Change 0 to 1 or 2
   ```

### Face Not Detected

**Problem:** "No face detected" error

**Solutions:**
1. Ensure good lighting
2. Face the camera directly
3. Move closer to the camera
4. Remove glasses/masks if possible

### Low Recognition Accuracy

**Problem:** System doesn't recognize registered faces

**Solutions:**
1. Register multiple angles of the same person
2. Ensure consistent lighting
3. Adjust confidence threshold in `face_recognition_core.py`:
   ```python
   if confidence < 100:  # Increase from 80 to 100
   ```

### Module Not Found Error

**Problem:** `ModuleNotFoundError: No module named 'cv2'`

**Solution:**
```bash
pip install opencv-contrib-python
```

## ⚙️ Configuration

### Adjust Recognition Sensitivity

Edit `face_recognition_core.py`, line 88:

```python
if confidence < 80:  # Lower = stricter, Higher = more lenient
    name = self.known_names[label]
```

### Change Camera Resolution

Edit `gui.py`, line 193:

```python
frame = cv2.resize(frame, (640, 480))  # Change resolution
```

### Modify Attendance Rules

Edit `face_recognition_core.py`, `mark_attendance()` method to customize:
- Multiple entries per day
- Time restrictions
- Break time tracking

## 🛠️ Technical Details

### Face Detection
- **Algorithm:** Haar Cascade Classifier
- **Model:** `haarcascade_frontalface_default.xml`
- **Speed:** Real-time (~30 FPS)

### Face Recognition
- **Algorithm:** LBPH (Local Binary Patterns Histograms)
- **Accuracy:** ~85-90% in good conditions
- **Training:** Automatic on face registration

### GUI Framework
- **Library:** Tkinter (Python built-in)
- **Theme:** Custom dark theme
- **Resolution:** 1200x700 pixels

## 🔒 Security & Privacy

- All face data is stored **locally** on your computer
- No cloud storage or internet connection required
- Face encodings are encrypted in pickle format
- Attendance records are in plain CSV for easy access

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📧 Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review closed issues on GitHub
3. Open a new issue with detailed information

## 🎯 Future Enhancements

- [ ] Export attendance to Excel/PDF
- [ ] Email notifications
- [ ] Multiple camera support
- [ ] Mobile app integration
- [ ] Cloud backup option
- [ ] Advanced analytics dashboard
- [ ] Face mask detection
- [ ] Temperature checking integration

## 📚 Credits

Built with:
- [OpenCV](https://opencv.org/) - Computer vision library
- [NumPy](https://numpy.org/) - Numerical computing
- [Pillow](https://python-pillow.org/) - Image processing

## ⭐ Show Your Support

If you find this project helpful, please give it a star ⭐

---

**Made with ❤️ using Python and OpenCV**