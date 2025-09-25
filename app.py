
from flask import Flask, request ,jsonify 
from database import db
from models import Task


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] =  'postgresql://apple@localhost:5432/task_manager'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)


# Create database tables
with app.app_context():
    db.create_all()

@app.route('/create_task',methods=['POST'])
def create_task():
    payload = request.get_json()
    new_task = Task(
        title= payload.get('title'),
        description = payload.get('description')
    )
    db.session.add(new_task)
    db.session.commit()
    return jsonify(new_task.to_dict()),201

@app.route('/get_all_tasks',methods=['GET'])
def get_all_tasks():
    tasks = Task.query.all()
    return jsonify([task.to_dict()  for task in tasks]),200

@app.route('/get_task/<int:task_id>')
def get_task_by_id(task_id):
    task = Task.query.get_or_404(task_id)
    return jsonify(task.to_dict()),200

@app.route('/update_task/<int:task_id>',methods=['PUT'])
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    payload = request.get_json()
    task.title = payload.get('title',task.title)
    task.description = payload.get('description',task.description)
    task.completed = payload.get('completed',task.completed)
    db.session.commit()
    return jsonify(task.to_dict()),200

@app.route('/delete_task/<int:task_id>',methods=['DELETE'])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": "Task deleted"}), 200

if __name__ == "__main__":
    app.run(debug=True)