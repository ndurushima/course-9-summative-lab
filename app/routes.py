from flask import Flask, Blueprint, jsonify, request
from .models import (
    WorkoutSchema, WorkoutDetailsSchema, ExerciseDetailsSchema, ExerciseSchema, WorkoutExerciseSchema, WorkoutExercise, WorkoutExerciseWithExerciseSchema, Workout, Exercise, db
)

api_bp = Blueprint('api', __name__)

workout_schema = WorkoutSchema()
workout_detail_schema = WorkoutDetailsSchema()
exercise_schema = ExerciseSchema()
exercise_detail_schema = ExerciseDetailsSchema()
workout_exercise_schema = WorkoutExerciseSchema()
workout_exercise_with_exercise_schema = WorkoutExerciseWithExerciseSchema()



@api_bp.get('/workouts')
def list_workouts():
    workouts = Workout.query.order_by(Workout.id.asc()).all()
    data = WorkoutSchema(many=True).dump(workouts)
    return jsonify(data), 200


@api_bp.get('/workouts/<int:workout_id>')
def get_workout(workout_id):
    workout = Workout.query.get_or_404(workout_id)
    data = workout_detail_schema.dump(workout)
    return jsonify(data), 200


@api_bp.post('/workouts')
def create_workout():
    payload = request.get_json()
    data = workout_schema.load(payload)
    w = Workout(**data)
    db.session.add(w)
    db.session.commit()

    return jsonify(workout_schema.dump(w)), 201


@api_bp.delete('/workouts/<int:workout_id>')
def delete_workout(workout_id):
    workout = Workout.query.get_or_404(workout_id)

    db.session.delete(workout)
    db.session.commit()
    return jsonify({"message": "Workout deleted"}), 200



@api_bp.get('/exercises')
def list_exercises():
    exercises = Exercise.query.order_by(Exercise.id.asc()).all()
    data = ExerciseSchema(many=True).dump(exercises)
    return jsonify(data), 200


@api_bp.get('/exercises/<int:exercise_id>')
def get_exercise(exercise_id):
    exercise = Exercise.query.get_or_404(exercise_id)
    data = exercise_detail_schema.dump(exercise)
    return jsonify(data), 200


@api_bp.post('/exercises')
def create_exercise():
    payload = request.get_json()
    data = exercise_schema.load(payload)
    e = Exercise(**data)
    db.session.add(e)
    db.session.commit()

    return jsonify(exercise_schema.dump(e)), 201


@api_bp.delete('/exercises/<int:exercise_id>')
def delete_exercise(exercise_id):
    exercise = Exercise.query.get_or_404(exercise_id)

    db.session.delete(exercise)
    db.session.commit()
    return jsonify({"message": "Exercise deleted"}), 200


@api_bp.post('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises')
def add_exercise_to_workout(workout_id, exercise_id):

    exercise = Exercise.query.get_or_404(exercise_id)
    workout = Workout.query.get_or_404(workout_id)

    payload = request.get_json() or {}

    fields = workout_exercise_schema.load({
        "reps": payload.get("reps"),
        "sets": payload.get("sets"),
        "duration_seconds": payload.get("duration_seconds"),
    },
    partial=("workout_id", "exercise_id"),
    )

    we = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=exercise.id,
        **fields
    )
    db.session.add(we)
    db.session.commit()

    data = workout_exercise_with_exercise_schema.dump(we)
    return jsonify(data), 201