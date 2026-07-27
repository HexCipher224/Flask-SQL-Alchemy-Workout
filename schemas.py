from marshmallow import Schema, fields, validate

class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=2, max=100))
    category = fields.Str(required=True, validate=validate.OneOf(
        ["Cardio", "Strength", "Flexibility", "Balance"], 
        error="Category must be Cardio, Strength, Flexibility, or Balance."
    ))

class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(required=True)
    exercise_id = fields.Int(required=True)
    sets = fields.Int(required=True, validate=validate.Range(min=1, error="Sets must be at least 1."))
    reps = fields.Int(required=True, validate=validate.Range(min=1, error="Reps must be at least 1."))
    duration_minutes = fields.Int(allow_none=True, validate=validate.Range(min=1))

    # Nesting Exercise object inside the join model response
    exercise = fields.Nested(ExerciseSchema, dump_only=True)

class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=3, max=100))
    date = fields.Str(required=True)

    # Nesting WorkoutExercises inside Workouts response
    workout_exercises = fields.Nested(WorkoutExerciseSchema, many=True, dump_only=True)

# Single & collection instances for API use
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()