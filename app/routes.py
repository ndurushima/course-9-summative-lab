from flask import Flask, Blueprint, jsonify, request
from .models import (
    WorkoutSchema, WorkoutDetailsSchema, ExerciseDetailsSchema, ExerciseSchema, WorkoutExerciseSchema, WorkoutExerciseWithExerciseSchema, Workout, Exercise, db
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
    """
    Delete a workout.
    Stretch: also delete associated WorkoutExercises (if cascade not configured).
    """
    workout = Workout.query.get_or_404(workout_id)

    # Stretch goal safeguard if cascade isn't configured on the relationship:
    WorkoutExercise.query.filter_by(workout_id=workout.id).delete(synchronize_session=False)

    db.session.delete(workout)
    db.session.commit()
    return jsonify({"message": "Workout deleted"}), 200