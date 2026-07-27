from config import app, api
from models import Workout, Exercise, WorkoutExercise
from resources.workouts import WorkoutListResource, WorkoutResource
from resources.exercises import ExerciseListResource, ExerciseResource
from resources.workout_exercises import WorkoutExerciseResource

# Register Workout endpoints
api.add_resource(WorkoutListResource, "/workouts")
api.add_resource(WorkoutResource, "/workouts/<int:id>")

# Register Exercise endpoints
api.add_resource(ExerciseListResource, "/exercises")
api.add_resource(ExerciseResource, "/exercises/<int:id>")

# Register WorkoutExercise endpoints
api.add_resource(WorkoutExerciseResource, "/workout-exercises")

# Import your resources here when you create them
# from controllers.workout import WorkoutList, WorkoutByID
# from controllers.exercise import ExerciseList, ExerciseByID

# Register API resources here
# api.add_resource(WorkoutList, "/workouts")
# api.add_resource(WorkoutByID, "/workouts/<int:id>")
# api.add_resource(ExerciseList, "/exercises")
# api.add_resource(ExerciseByID, "/exercises/<int:id>")

@app.route("/")
def index():
    return {
        "message": "Flask SQLAlchemy Workout API is running!"
    }, 200

if __name__ == "__main__":
    app.run(port=5555, debug=True)