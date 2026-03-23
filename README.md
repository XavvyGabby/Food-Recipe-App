Heated Haven recipe app

[] Overview:
This is a Django made application while a sole purpose of explore other people's recipes and you can also showcase you skills by posting your own recipes.

[] Features:
- Login
- Register
- Carousel UI
- Add, Edit, Delete recipes
- Search function
- Bookmark/Save function
- Chef's Special video

[] How to Install
- Make sure you have Python Installed to work!
  
1. Clone the repository
Terminal:
git clone https://github.com/XavvyGabby/Food-Recipe-App.git
cd Food-Recipe-App

2. Setup a Virtual Environment
Terminal:
python -m venv venv

3. Activate the Virtual Environment
Terminal:
venv\Scripts\activate

4. Install Dependencies
Terminal:
pip install -r requirements.txt

5. Run Migrations
Terminal:
python manage.py migrate

6. Run the server
Terminal:
python manage.py runserver

[] Project Structure
RecipeApp/
    │── recipes/
    │   ├── models.py
    │   ├── views.py
    │   ├── forms.py
    │   ├── templates/
    │── static/
    │── media/

[] Bookmark System
- Users can save the recipes that they like.
- It uses the ManytoMany relationship so they can save HEAPS if they wanted to.

[] Search 
- You can search people's Recipe or the User they can show you the recipes that specific user.
- It can extended to search the intruction and the recipes (But not recommend or it'll get messy)

[] Common Issue
1. Profile Error: 
  'User' object has no attribute 'profile'

Fix: Ensure that the profile model and signals are configured and ready to go.

2. Large file on push error.
Use:
Terminal:
git rm --cached <file name>

[] Future features to add for Future Xander:
- Ratings
- Comments
- Trending recipes (filtered by ratings, comments, and saved)
- Like function
- Improved searching function


[Developed by: Xander Gabriel Salamat :) ]
