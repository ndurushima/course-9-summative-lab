#!/usr/bin/env python3
from datetime import date
from app.app import app
from app.models import db, Workout, Exercise, WorkoutExercise

def run():
    with app.app_context():
        
        db.drop_all()
        db.create_all()


        bench = Exercise(name="Bench Press", category="Strength", equipment_needed=True)
        squat = Exercise(name="Back Squat", category="Strength", equipment_needed=True)
        plank = Exercise(name="Plank", category="Core", equipment_needed=False)
        db.session.add_all([bench, squat, plank])

        push_day = Workout(date=date.today(), duration_minutes=45, notes="Chest/Shoulders/Tris")
        legs_core = Workout(date=date.today(), duration_minutes=35, notes="Legs/Core")
        db.session.add_all([push_day, legs_core])
        db.session.flush()  

        we1 = WorkoutExercise(workout_id=push_day.id, exercise_id=bench.id, reps=8, sets=4)
        we2 = WorkoutExercise(workout_id=legs_core.id, exercise_id=squat.id, reps=5, sets=5)
        we3 = WorkoutExercise(workout_id=legs_core.id, exercise_id=plank.id, duration_seconds=60)

        db.session.add_all([we1, we2, we3])
        db.session.commit()

        print("Seeded:")
        print(f"  Workouts: {Workout.query.count()}")
        print(f"  Exercises: {Exercise.query.count()}")
        print(f"  WorkoutExercises: {WorkoutExercise.query.count()}")

if __name__ == "__main__":
    run()