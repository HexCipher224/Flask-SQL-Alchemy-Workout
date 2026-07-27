from config import app, db
from models import Workout, Exercise, WorkoutExercise

with app.app_context():
    print("Clearing database...")

    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    print("Seeding exercises...")

    pushups = Exercise(
        name="Push Ups",
        category="Strength"
    )

    squats = Exercise(
        name="Squats",
        category="Strength"
    )

    running = Exercise(
        name="Running",
        category="Cardio"
    )

    plank = Exercise(
        name="Plank",
        category="Balance"
    )

    stretching = Exercise(
        name="Stretching",
        category="Flexibility"
    )

    db.session.add_all([
        pushups,
        squats,
        running,
        plank,
        stretching
    ])

    print("Seeding workouts...")

    workout1 = Workout(
        name="Upper Body Day",
        date="2026-07-27"
    )

    workout2 = Workout(
        name="Leg Day",
        date="2026-07-28"
    )

    workout3 = Workout(
        name="Morning Cardio",
        date="2026-07-29"
    )

    db.session.add_all([
        workout1,
        workout2,
        workout3
    ])

    db.session.commit()

    print("Linking exercises to workouts...")

    db.session.add_all([
        WorkoutExercise(
            workout_id=workout1.id,
            exercise_id=pushups.id,
            sets=4,
            reps=15
        ),
        WorkoutExercise(
            workout_id=workout2.id,
            exercise_id=squats.id,
            sets=5,
            reps=12
        ),
        WorkoutExercise(
            workout_id=workout3.id,
            exercise_id=running.id,
            sets=1,
            reps=1,
            duration_minutes=30
        ),
        WorkoutExercise(
            workout_id=workout1.id,
            exercise_id=plank.id,
            sets=3,
            reps=1,
            duration_minutes=2
        ),
        WorkoutExercise(
            workout_id=workout3.id,
            exercise_id=stretching.id,
            sets=2,
            reps=10
        )
    ])

    db.session.commit()

    print("Database seeded successfully!")