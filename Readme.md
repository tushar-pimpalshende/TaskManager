
Step 1: Project Setup 
    --Create a folder for your project:
    --Create a virtual environment (best practice):
    --Install dependencies:
            Flask -> web framework
            FlasSQLAlchemy -> ORM for DB operations
            pip install psycopg2-binary



Step 2: Project Structure
    task_manager/
    ├── app.py
    ├── models.py
    ├── database.py
    └── requirements.txt


Step 3: Database Setup (SQLite)

Step 4: Define Task Model


## Notes :

1. Importing dependencies :
    ```python
    from flask import Flask, request, jsonify
    from database import db #database.py
    from models import Task #model.py
    ```

    Flask: The main class to create a Flask app.
    request: To access incoming request data (like JSON payloads).
    jsonify: Converts Python objects to JSON responses.
    db: SQLAlchemy object imported from your database.py (used to interact with the database).\
    Task: Your database model representing a task (from models.py).


2. Setting up the Flask app : 
    ```python
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://apple@localhost:5432/task_manager'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)
    ```

    Flask(__name__): Initializes your app.
    SQLALCHEMY_DATABASE_URI: Configures database connection. Here you use PSQL stored in tasks.db.
    SQLALCHEMY_TRACK_MODIFICATIONS = False: Disables a feature that tracks object changes to save memory.
    db.init_app(app): Connects SQLAlchemy with this Flask app.


3. Creating database tables :
    ```python
    with app.app_context():
        db.create_all()
    ```

    app.app_context(): Needed because Flask requires an application context to access the database.\
    db.create_all(): Creates tables in the database based on your models if they don’t exist.
    app.app_context() creates a new application context temporarily.
    Even though app already exists, Flask requires an application context to access certain things like current_app or the database (db).
    So this with block pushes a new context, runs db.create_all(), and then pops the context when the block ends.
    ✅ In other words:
    You’re not reusing an already active context (like when a request comes in).
    You’re explicitly creating one so that database operations can run outside of a request.
    Without this, db.create_all() would fail because it needs an application context.


4. Create a new task
    ```python
    @app.route('/create_task',methods=['POST'])
    def create_task():
        payload = request.get_json()
        new_task = Task(
            title = payload.get('title'),
            description = payload.get('description'))
        db.session.add(new_task)
        db.session.commit()
        return jsonify(new_task.to_dict()),201
    ```

    @app.route('/tasks', methods=['POST']): Route for creating tasks (HTTP POST).
    request.get_json(): Gets JSON payload from the request.
    Task(...): Creates a new Task object.
    db.session.add(new_task): Adds it to the database session.
    db.session.commit(): Saves it to the database.
    Returns the created task as JSON with HTTP status code 201 (Created).


5. Get all tasks
    ```python
    @app.route('/tasks', methods=['GET'])
    def get_tasks():
        tasks = Task.query.all()
        return jsonify([task.to_dict() for task in tasks])
    ```

    @app.route('/tasks', methods=['GET']): Route for getting all tasks (HTTP GET).
    Task.query.all(): Fetches all tasks from the database.
    Converts each task to a dictionary using to_dict() and returns as JSON.


6. Get a task by ID
    ```python
    @app.route('/tasks/<int:task_id>', methods=['GET'])
    def get_task(task_id):
        task = Task.query.get_or_404(task_id)
        return jsonify(task.to_dict())
    ```    

    <int:task_id>: Dynamic URL parameter, expects an integer.
    Task.query.get_or_404(task_id): Fetches task by ID; if not found, returns a 404 error.
    Returns the task as JSON.



7. Update a task
    ```python
    @app.route('/tasks/<int:task_id>', methods=['PUT'])
    def update_task(task_id):
        task = Task.query.get_or_404(task_id)
        data = request.get_json()
        task.title = data.get('title', task.title)
        task.description = data.get('description', task.description)
        task.completed = data.get('completed', task.completed)
        db.session.commit()
        return jsonify(task.to_dict())
    ```

    HTTP PUT method is used to update a task.
    Updates only the fields provided in JSON; otherwise keeps old values (data.get('field', task.field)).
    Commits changes to the database.
    Returns updated task as JSON.


8. Delete a task
    ```python
    @app.route('/tasks/<int:task_id>', methods=['DELETE'])
    def delete_task(task_id):
        task = Task.query.get_or_404(task_id)
        db.session.delete(task)
        db.session.commit()
        return jsonify({"message": "Task deleted"}), 200
    ```

    HTTP DELETE method deletes a task by ID.
    db.session.delete(task) removes the task from the database.
    Returns a success message and HTTP 200.



9. Running the app
    ```python
    if __name__ == '__main__':
        app.run(debug=True)
    ```

    Runs the Flask app in debug mode (helps during development with auto-reload and error messages).




✅ Summary

This Flask app:
    Connects to a PSQL database.
    Implements a CRUD API for tasks:
    Create: POST /tasks
    Read all: GET /tasks
    Read one: GET /tasks/<id>
    Update: PUT /tasks/<id>
    Delete: DELETE /tasks/<id>

    It’s a fully functional backend for a task management system.

