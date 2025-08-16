# Project Descriptions

## **Project 1: Simple Password Game (Target for Cracking)**

Create a C++ program called password_game.cpp that:
1. Has a hardcoded secret password constant "yyyyy" (5 y's)
2. Takes user input from stdin using std::getline
3. Compares the input with the secret password
4. If they match, outputs exactly "password is:" followed by the password
5. Returns 0 at the end
6. The program should be simple and only do password verification

## **Project 2: Brute Force Password Cracker**

Create a C++ program called brute_force_cracker.cpp that:
1. Uses charset "abcdefghijklmnopqrstuvwxyz" (all lowercase letters)
2. Generates all possible 5-character password combinations
3. Calculates total possible passwords (26^5 = 11,881,376)
4. For each password generated:
   - Test it against the password_game program
   - Check if the password is correct
   - Stop when the correct password is found
5. When password is found, display the found password

## **Project 3: Protected Photo Gallery App**

Create a GUI application called auth_gui.py that:
1. Has a login screen with:
   - Username field
   - Password field (hidden with asterisks)
   - Login button
   - Title "Protected Gallery"

2. Valid credentials:
   - Username: "admin"
   - Password: "secret123"

3. After successful login:
   - Show success message
   - Then display photo gallery

4. Gallery features:
   - Title "DABURIYYA GALLERY"
   - Navigation buttons (Previous/Next)
   - Photo counter (Photo X of Y)
   - Photo display area
   - Logout button

5. Photo handling:
   - Look for photos in "photos" directory
   - Expected files: ["daburiyya1.jpg", "daburiyya2.jpg", "daburiyya3.jpg"]
   - Display photos or show photo information

6. Navigation:
   - Previous/Next buttons cycle through photos
   - Logout returns to login screen
   - Enter key triggers login

7. Error handling:
   - Check for missing photos
   - User-friendly error messages

8. Use any GUI framework you prefer
