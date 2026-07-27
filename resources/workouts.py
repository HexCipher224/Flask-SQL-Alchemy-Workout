from flask import request
from flask_restful import Resource
from config import db
from models import Workout
from schemas import workout_schema, workouts_schema


class WorkoutListResource(Resource):
    def get(self):
        workouts = Workout.query.all()
        return workouts_schema.dump(workouts), 200

    def post(self):
        data = request.get_json()

        errors = workout_schema.validate(data)
        if errors:
            return {"errors": errors}, 400

        workout = Workout(
            name=data["name"],
            date=data["date"]
        )

        db.session.add(workout)
        db.session.commit()

        return workout_schema.dump(workout), 201


class WorkoutResource(Resource):
    def get(self, id):
        workout = Workout.query.get(id)

        if workout is None:
            return {"error": "Workout not found"}, 404

        return workout_schema.dump(workout), 200

    def delete(self, id):
        workout = Workout.query.get(id)

        if workout is None:
            return {"error": "Workout not found"}, 404

        db.session.delete(workout)
        db.session.commit()

        return {}, 204