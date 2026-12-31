# todolist: This flask application creates a backend for processing todo requests. To run in a dev environment, type
python3 -m venv venv
source venv/bin/activate
pip3 install -r requirements.txt
flask run

For adding a new user, 
http://localhost:5000/users/add

For adding a new task for this user,
http://localhost:5000/tasks/add
