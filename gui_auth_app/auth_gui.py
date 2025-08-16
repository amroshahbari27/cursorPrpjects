import tkinter as tk
from tkinter import messagebox
import os

# Try to import PIL for image handling, but provide fallback if it fails
try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
    print("PIL/Pillow available - Gallery will display actual images!")
except ImportError:
    PIL_AVAILABLE = False
    print("Warning: PIL/Pillow not available. Gallery will show photo information instead of images.")

class SimpleAuthApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Protected Gallery")
        self.root.geometry("800x600")  # Increased size for better image display
        self.root.configure(bg='#1e1e1e')
        
        # Credentials
        self.valid_username = "admin"
        self.valid_password = "secret123"
        
        # Photo data
        self.photos_dir = "photos"
        self.photo_files = ["daburiyya1.jpg", "daburiyya2.jpg", "daburiyya3.jpg"]
        self.current_photo_index = 0
        self.photo_images = []  # Store PhotoImage objects
        
        # Start with login screen
        self.show_login_screen()
    
    def show_login_screen(self):
        """Show the login screen - clear everything first"""
        # Clear ALL widgets from root window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Reset photo index
        self.current_photo_index = 0
        self.photo_images = []
        
        # Create main frame for login
        main_frame = tk.Frame(self.root, bg='#1e1e1e', padx=30, pady=30)
        main_frame.pack(fill='both', padx=20, pady=20)
        
        # Title - REMOVED EMOJI to prevent segmentation fault
        title_label = tk.Label(main_frame, text="PROTECTED GALLERY", 
                              font=("Arial", 20, "bold"), bg='#1e1e1e', fg='#00ff88')
        title_label.pack(pady=(0, 30))
        
        # Username
        username_label = tk.Label(main_frame, text="Username:", 
                                 font=("Arial", 12), bg='#1e1e1e', fg='#ffffff')
        username_label.pack(anchor='w')
        
        self.username_entry = tk.Entry(main_frame, font=("Arial", 12), 
                                      width=25, bg='#444444', fg='#ffffff', insertbackground='#ffffff')
        self.username_entry.pack(fill='x', pady=(5, 15))
        
        # Password
        password_label = tk.Label(main_frame, text="Password:", 
                                 font=("Arial", 12), bg='#1e1e1e', fg='#ffffff')
        password_label.pack(anchor='w')
        
        self.password_entry = tk.Entry(main_frame, font=("Arial", 12), 
                                      width=25, bg='#444444', fg='#ffffff', show="*", insertbackground='#ffffff')
        self.password_entry.pack(fill='x', pady=(5, 25))
        
        # Login button
        login_button = tk.Button(main_frame, text="Login", 
                                font=("Arial", 14, "bold"), 
                                bg='#00ff88', fg='#000000', 
                                relief='flat', padx=40, pady=10,
                                command=self.authenticate)
        login_button.pack(pady=10)
        
        # Result label
        self.result_label = tk.Label(main_frame, text="", 
                                    font=("Arial", 12), bg='#1e1e1e', fg='#ff4444')
        self.result_label.pack(pady=20)
        
        # Bind Enter key
        self.root.bind('<Return>', lambda event: self.authenticate())
        
        # Focus on username entry
        self.username_entry.focus()
    
    def authenticate(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            self.show_result("Please enter both username and password", "error")
            return
        
        if username == self.valid_username and password == self.valid_password:
            self.show_result("Access granted! Welcome to the gallery.", "success")
            self.root.after(2000, self.show_gallery)
        else:
            self.show_result("Invalid credentials. Access denied.", "error")
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus()
    
    def show_result(self, message, result_type):
        if result_type == "success":
            self.result_label.config(text=message, fg='#00ff88')
        else:
            self.result_label.config(text=message, fg='#ff4444')
    
    def load_photos(self):
        """Load all photos into memory"""
        self.photo_images = []
        if not PIL_AVAILABLE:
            # If PIL is not available, create placeholder data
            for photo_file in self.photo_files:
                self.photo_images.append(None)
            return
            
        for photo_file in self.photo_files:
            try:
                photo_path = os.path.join(self.photos_dir, photo_file)
                if os.path.exists(photo_path):
                    # Load and resize image
                    image = Image.open(photo_path)
                    # Resize to fit gallery (maintain aspect ratio)
                    image.thumbnail((400, 300), Image.Resampling.LANCZOS)
                    photo = ImageTk.PhotoImage(image)
                    self.photo_images.append(photo)
                    print(f"Successfully loaded: {photo_file}")
                else:
                    print(f"Photo not found: {photo_path}")
                    self.photo_images.append(None)
            except Exception as e:
                print(f"Error loading {photo_file}: {e}")
                self.photo_images.append(None)
    
    def show_gallery(self):
        """Show the gallery - clear everything first"""
        # Load photos first
        self.load_photos()
        
        # Clear ALL widgets from root window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Create gallery frame
        gallery_frame = tk.Frame(self.root, bg='#1e1e1e', padx=30, pady=30)
        gallery_frame.pack(fill='both', padx=20, pady=20)
        
        # Gallery title - REMOVED EMOJI to prevent segmentation fault
        title_label = tk.Label(gallery_frame, text="DABURIYYA GALLERY", 
                              font=("Arial", 20, "bold"), bg='#1e1e1e', fg='#00ff88')
        title_label.pack(pady=(0, 20))
        
        # Navigation frame
        nav_frame = tk.Frame(gallery_frame, bg='#1e1e1e')
        nav_frame.pack(fill='x', pady=(0, 20))
        
        # Previous button
        prev_button = tk.Button(nav_frame, text="Previous", 
                               font=("Arial", 12), 
                               bg='#333333', fg='#ffffff', 
                               relief='flat', padx=20, pady=8,
                               command=self.previous_photo)
        prev_button.pack(side='left')
        
        # Photo counter
        self.photo_counter = tk.Label(nav_frame, text=f"Photo {self.current_photo_index + 1} of {len(self.photo_files)}", 
                                     font=("Arial", 12), bg='#1e1e1e', fg='#cccccc')
        self.photo_counter.pack(side='left', padx=20)
        
        # Next button
        next_button = tk.Button(nav_frame, text="Next", 
                               font=("Arial", 12), 
                               bg='#333333', fg='#ffffff', 
                               relief='flat', padx=20, pady=8,
                               command=self.next_photo)
        next_button.pack(side='left')
        
        # Photo display frame
        self.photo_frame = tk.Frame(gallery_frame, bg='#1e1e1e')
        self.photo_frame.pack(fill='both', expand=True)
        
        # Load first photo
        self.display_current_photo()
        
        # Logout button
        logout_button = tk.Button(gallery_frame, text="Logout", 
                                 font=("Arial", 12), 
                                 bg='#ff4444', fg='#ffffff', 
                                 relief='flat', padx=30, pady=8,
                                 command=self.logout)
        logout_button.pack(pady=20)
    
    def display_current_photo(self):
        """Display the current photo"""
        # Clear previous photo
        for widget in self.photo_frame.winfo_children():
            widget.destroy()
        
        photo_name = self.photo_files[self.current_photo_index]
        photo_path = os.path.join(self.photos_dir, photo_name)
        
        if PIL_AVAILABLE and (self.current_photo_index < len(self.photo_images) and 
                              self.photo_images[self.current_photo_index] is not None):
            
            # Create photo display
            photo_label = tk.Label(self.photo_frame, 
                                  image=self.photo_images[self.current_photo_index],
                                  bg='#1e1e1e')
            photo_label.pack(expand=True)
            
            # Photo info below
            info_frame = tk.Frame(self.photo_frame, bg='#1e1e1e')
            info_frame.pack(fill='x', pady=10)
            
            info_label = tk.Label(info_frame, text=f"Photo: {photo_name}", 
                                 font=("Arial", 12), bg='#1e1e1e', fg='#cccccc')
            info_label.pack()
            
        else:
            # Show photo information instead of image
            info_frame = tk.Frame(self.photo_frame, bg='#1e1e1e')
            info_frame.pack(expand=True)
            
            # Large photo icon
            photo_icon = tk.Label(info_frame, text="PHOTO", 
                                 font=("Arial", 72), bg='#1e1e1e', fg='#00ff88')
            photo_icon.pack(pady=20)
            
            # Photo title
            photo_title = tk.Label(info_frame, text=f"Daburiyya Photo #{self.current_photo_index + 1}", 
                                  font=("Arial", 12), bg='#1e1e1e', fg='#ffffff')
            photo_title.pack(pady=10)
            
            # File details
            if os.path.exists(photo_path):
                file_size = os.path.getsize(photo_path)
                file_size_kb = file_size / 1024
                
                file_info = tk.Label(info_frame, text=f"File: {photo_name}", 
                                    font=("Arial", 12), bg='#1e1e1e', fg='#cccccc')
                file_info.pack(pady=5)
                
                size_info = tk.Label(info_frame, text=f"Size: {file_size_kb:.1f} KB", 
                                    font=("Arial", 12), bg='#1e1e1e', fg='#cccccc')
                size_info.pack(pady=5)
                
                status_label = tk.Label(info_frame, text="Photo loaded successfully", 
                                       font=("Arial", 10), bg='#1e1e1e', fg='#00ff88')
                status_label.pack(pady=10)
            else:
                error_label = tk.Label(info_frame, text=f"Photo not found: {photo_name}", 
                                      font=("Arial", 16), bg='#1e1e1e', fg='#ff4444')
                error_label.pack(pady=20)
        
        # Update counter
        self.photo_counter.config(text=f"Photo {self.current_photo_index + 1} of {len(self.photo_files)}")
    
    def next_photo(self):
        """Go to next photo"""
        self.current_photo_index = (self.current_photo_index + 1) % len(self.photo_files)
        self.display_current_photo()
    
    def previous_photo(self):
        """Go to previous photo"""
        self.current_photo_index = (self.current_photo_index - 1) % len(self.photo_files)
        self.display_current_photo()
    
    def logout(self):
        """Properly logout and return to login screen"""
        # Clear all widgets and show login screen
        self.show_login_screen()

def main():
    try:
        root = tk.Tk()
        app = SimpleAuthApp(root)
        root.mainloop()
    except Exception as e:
        print(f"Error starting application: {e}")
        print("Please check your tkinter installation")

if __name__ == "__main__":
    main()
