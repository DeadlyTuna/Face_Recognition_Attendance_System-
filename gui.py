import tkinter as tk
from tkinter import ttk, messagebox
import cv2
from PIL import Image, ImageTk
from face_recognition_core import FaceAttendanceSystem

class AttendanceGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition Attendance System")
        self.root.geometry("1200x700")
        self.root.configure(bg='#2c3e50')
        
        self.system = FaceAttendanceSystem()
        self.cap = None
        self.is_running = False
        self.current_mode = None
        
        self.setup_ui()
        
    def setup_ui(self):
        title_frame = tk.Frame(self.root, bg='#34495e', height=80)
        title_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = tk.Label(title_frame, text="Face Recognition Attendance System",
                              font=('Arial', 24, 'bold'), bg='#34495e', fg='white')
        title_label.pack(pady=20)
        
        main_container = tk.Frame(self.root, bg='#2c3e50')
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        left_panel = tk.Frame(main_container, bg='#34495e', relief=tk.RAISED, borderwidth=2)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        camera_label = tk.Label(left_panel, text="Camera Feed", font=('Arial', 14, 'bold'),
                               bg='#34495e', fg='white')
        camera_label.pack(pady=10)
        
        self.video_label = tk.Label(left_panel, bg='black')
        self.video_label.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        right_panel = tk.Frame(main_container, bg='#34495e', width=400, relief=tk.RAISED, borderwidth=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(10, 0))
        right_panel.pack_propagate(False)
        
        control_frame = tk.LabelFrame(right_panel, text="Controls", font=('Arial', 12, 'bold'),
                                     bg='#34495e', fg='white', padx=10, pady=10)
        control_frame.pack(fill=tk.X, padx=10, pady=10)
        
        register_frame = tk.Frame(control_frame, bg='#34495e')
        register_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(register_frame, text="Name:", font=('Arial', 10), bg='#34495e', fg='white').pack(side=tk.LEFT)
        self.name_entry = tk.Entry(register_frame, font=('Arial', 10), width=15)
        self.name_entry.pack(side=tk.LEFT, padx=5)
        
        self.register_btn = tk.Button(control_frame, text="📷 Register Face", 
                                     command=self.start_registration,
                                     bg='#3498db', fg='white', font=('Arial', 11, 'bold'),
                                     width=20, height=2, cursor='hand2')
        self.register_btn.pack(pady=5)
        
        self.recognize_btn = tk.Button(control_frame, text="✓ Start Attendance", 
                                      command=self.start_recognition,
                                      bg='#2ecc71', fg='white', font=('Arial', 11, 'bold'),
                                      width=20, height=2, cursor='hand2')
        self.recognize_btn.pack(pady=5)
        
        self.stop_btn = tk.Button(control_frame, text="⬛ Stop Camera", 
                                 command=self.stop_camera,
                                 bg='#e74c3c', fg='white', font=('Arial', 11, 'bold'),
                                 width=20, height=2, cursor='hand2', state=tk.DISABLED)
        self.stop_btn.pack(pady=5)
        
        status_frame = tk.LabelFrame(right_panel, text="Status", font=('Arial', 12, 'bold'),
                                    bg='#34495e', fg='white', padx=10, pady=10)
        status_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.status_label = tk.Label(status_frame, text="Ready", font=('Arial', 10),
                                    bg='#34495e', fg='#2ecc71', wraplength=350)
        self.status_label.pack()
        
        faces_frame = tk.LabelFrame(right_panel, text="Registered Faces", font=('Arial', 12, 'bold'),
                                   bg='#34495e', fg='white', padx=10, pady=10)
        faces_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.faces_listbox = tk.Listbox(faces_frame, font=('Arial', 10), bg='#2c3e50',
                                        fg='white', selectmode=tk.SINGLE, height=8)
        self.faces_listbox.pack(fill=tk.BOTH, expand=True)
        
        delete_btn = tk.Button(faces_frame, text="Delete Selected", command=self.delete_selected,
                              bg='#c0392b', fg='white', font=('Arial', 9), cursor='hand2')
        delete_btn.pack(pady=5)
        
        self.view_attendance_btn = tk.Button(right_panel, text="📋 View Attendance Records",
                                            command=self.show_attendance,
                                            bg='#9b59b6', fg='white', font=('Arial', 11, 'bold'),
                                            width=25, height=2, cursor='hand2')
        self.view_attendance_btn.pack(padx=10, pady=10)
        
        self.update_faces_list()
        
    def update_faces_list(self):
        self.faces_listbox.delete(0, tk.END)
        for name in self.system.get_registered_names():
            self.faces_listbox.insert(tk.END, name)
        
        count = len(self.system.get_registered_names())
        self.status_label.config(text=f"Ready | {count} face(s) registered")
    
    def delete_selected(self):
        selection = self.faces_listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a name to delete")
            return
        
        name = self.faces_listbox.get(selection[0])
        if messagebox.askyesno("Confirm Delete", f"Delete {name}?"):
            if self.system.delete_person(name):
                self.update_faces_list()
                messagebox.showinfo("Success", f"{name} deleted successfully")
    
    def start_registration(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showwarning("Warning", "Please enter a name")
            return
        
        if name in self.system.get_registered_names():
            messagebox.showwarning("Warning", f"{name} is already registered")
            return
        
        self.current_mode = 'register'
        self.is_running = True
        self.start_camera()
        
        self.register_btn.config(state=tk.DISABLED)
        self.recognize_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.status_label.config(text=f"Registration mode: {name}\nPress SPACE to capture", fg='#f39c12')
    
    def start_recognition(self):
        if len(self.system.get_registered_names()) == 0:
            messagebox.showwarning("Warning", "No faces registered yet!")
            return
        
        self.current_mode = 'recognize'
        self.is_running = True
        self.start_camera()
        
        self.register_btn.config(state=tk.DISABLED)
        self.recognize_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.status_label.config(text="Recognition mode: Active\nDetecting faces...", fg='#2ecc71')
    
    def start_camera(self):
        if self.cap is None:
            self.cap = cv2.VideoCapture(0)
        self.update_frame()
    
    def stop_camera(self):
        self.is_running = False
        
        if self.cap is not None:
            self.cap.release()
            self.cap = None
        
        self.video_label.config(image='')
        
        self.register_btn.config(state=tk.NORMAL)
        self.recognize_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        
        count = len(self.system.get_registered_names())
        self.status_label.config(text=f"Ready | {count} face(s) registered", fg='#2ecc71')
        self.current_mode = None
    
    def update_frame(self):
        if not self.is_running or self.cap is None:
            return
        
        ret, frame = self.cap.read()
        if not ret:
            self.stop_camera()
            return
        
        if self.current_mode == 'recognize':
            results = self.system.recognize_faces_in_frame(frame)
            
            for result in results:
                name = result['name']
                left, top, right, bottom = result['location']
                
                color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
                cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
                cv2.rectangle(frame, (left, bottom - 35), (right, bottom), color, cv2.FILLED)
                cv2.putText(frame, name, (left + 6, bottom - 6),
                           cv2.FONT_HERSHEY_DUPLEX, 0.8, (255, 255, 255), 1)
                
                if name != "Unknown":
                    if self.system.mark_attendance(name):
                        self.status_label.config(text=f"Attendance marked: {name}", fg='#2ecc71')
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame = cv2.resize(frame, (640, 480))
        img = Image.fromarray(frame)
        imgtk = ImageTk.PhotoImage(image=img)
        self.video_label.imgtk = imgtk
        self.video_label.configure(image=imgtk)
        
        self.root.bind('<space>', self.capture_face)
        
        self.root.after(10, self.update_frame)
    
    def capture_face(self, event=None):
        if self.current_mode != 'register' or not self.is_running:
            return
        
        ret, frame = self.cap.read()
        if ret:
            name = self.name_entry.get().strip()
            success, message = self.system.register_face_from_frame(frame, name)
            
            if success:
                messagebox.showinfo("Success", f"{name} registered successfully!")
                self.name_entry.delete(0, tk.END)
                self.update_faces_list()
                self.stop_camera()
            else:
                messagebox.showerror("Error", message)
    
    def show_attendance(self):
        records = self.system.get_attendance_records()
        
        if not records:
            messagebox.showinfo("Attendance", "No attendance records found")
            return
        
        attendance_window = tk.Toplevel(self.root)
        attendance_window.title("Attendance Records")
        attendance_window.geometry("600x500")
        attendance_window.configure(bg='#2c3e50')
        
        title = tk.Label(attendance_window, text="Attendance Records",
                        font=('Arial', 16, 'bold'), bg='#2c3e50', fg='white')
        title.pack(pady=10)
        
        tree_frame = tk.Frame(attendance_window, bg='#2c3e50')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree = ttk.Treeview(tree_frame, columns=('Name', 'Date', 'Time'),
                           show='headings', yscrollcommand=scrollbar.set)
        scrollbar.config(command=tree.yview)
        
        tree.heading('Name', text='Name')
        tree.heading('Date', text='Date')
        tree.heading('Time', text='Time')
        
        tree.column('Name', width=200)
        tree.column('Date', width=150)
        tree.column('Time', width=150)
        
        for record in records:
            tree.insert('', tk.END, values=(record['name'], record['date'], record['time']))
        
        tree.pack(fill=tk.BOTH, expand=True)
        
        close_btn = tk.Button(attendance_window, text="Close", command=attendance_window.destroy,
                             bg='#e74c3c', fg='white', font=('Arial', 11, 'bold'),
                             width=15, cursor='hand2')
        close_btn.pack(pady=10)
    
    def on_closing(self):
        self.is_running = False
        if self.cap is not None:
            self.cap.release()
        self.root.destroy()