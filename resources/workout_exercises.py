from flask import request
from flask_restful import Resource

from config import db
from models import WorkoutExercise
from schemas import workout_exercise_schema


class WorkoutExerciseResource(Resource):
    def post(self):
        data = request.get_json()

        errors = workout_exercise_schema.validate(data)
        if errors:
            return {"errors": errors}, 400

        workout_exercise = WorkoutExercise(
            workout_id=data["workout_id"],
            exercise_id=data["exercise_id"],
            sets=data["sets"],
            reps=data["reps"],
            duration_minutes=data.get("duration_minutes")
        )

        db.session.add(workout_exercise)
        db.session.commit()

        return workout_exercise_schema.dump(workout_exercise), 201