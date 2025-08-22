from flask import Flask, Blueprint, jsonify, request
from .models import (
    WorkoutSchema, WorkoutDetailsSchema, ExerciseDetailsSchema, ExerciseSchema, WorkoutExerciseSchema, WorkoutExerciseWithExerciseSchema, Workout, Exercise, db
)

api_bp = Blueprint('api', __name__)

workout_detail_schema = WorkoutDetailsSchema()
workout_schema = WorkoutSchema()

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