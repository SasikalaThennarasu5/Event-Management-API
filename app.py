from flask import Flask, request, render_template
from flask_restful import Api, Resource
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
api = Api(app)

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    date = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=False)

with app.app_context():
    db.create_all()

class EventResource(Resource):
    def get(self, id=None):
        if id:
            item = Event.query.get(id)
            if not item:
                return {"message": "Event not found"}, 404
            return {"id": item.id, "name": item.name, "date": item.date, "location": item.location}
        items = Event.query.all()
        return [{"id": i.id, "name": i.name, "date": i.date, "location": i.location} for i in items]

    def post(self):
        data = request.get_json()
        item = Event(name=data["name"], date=data["date"], location=data["location"])
        db.session.add(item)
        db.session.commit()
        return {"message": "Event created"}, 201

    def put(self, id):
        item = Event.query.get(id)
        if not item:
            return {"message": "Event not found"}, 404
        data = request.get_json()
        if "name" in data:
            item.name = data["name"]
        if "date" in data:
            item.date = data["date"]
        if "location" in data:
            item.location = data["location"]
        db.session.commit()
        return {"message": "Event updated"}

    def delete(self, id):
        item = Event.query.get(id)
        if not item:
            return {"message": "Event not found"}, 404
        db.session.delete(item)
        db.session.commit()
        return {"message": "Event deleted"}

api.add_resource(EventResource, '/api/events', '/api/events/<int:id>')

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
