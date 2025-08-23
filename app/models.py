from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint
from sqlalchemy.orm import validates
from datetime import date
from marshmallow import Schema, fields, ValidationError, validates as marshmallow_validates, post_load

db = SQLAlchemy()

class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
    reps = db.Column(db.Integer, nullable=True)
    sets = db.Column(db.Integer, nullable=True)
    duration_seconds = db.Column(db.Integer, nullable=True)

    __table_args__ = (
        CheckConstraint("reps IS NULL OR reps >= 0", name="ck_we_reps_nonneg"),
        CheckConstraint("sets IS NULL OR sets >= 0", name="ck_we_sets_nonneg"),
    )

    workout = db.relationship("Workout", back_populates="workout_exercises")
    exercise = db.relationship("Exercise", back_populates="workout_exercises", viewonly=True)

    @validates('reps', 'sets')
    def validate_metrics(self, key, value):
        if value is None:
            return None
        if not isinstance(value, int):
            raise ValueError(f"{key} must be an integer")
        if value < 0:
            raise ValueError(f"{key} must be non negative")
        return value

    @validates('workout_id', 'exercise_id')
    def validate_fk(self, key, value):
        if value is None:
            raise ValueError("Key cannot be none")
        return value


class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, default=date.today) 
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)

    __table_args__ = (
        CheckConstraint("duration_minutes >= 0", name="ck_duration_minutes_positive"),
    )

    workout_exercises = db.relationship("WorkoutExercise", back_populates="workout")
    exercises = db.relationship("Exercise", secondary="workout_exercises", back_populates="workouts")

    @validates('date')
    def validate_date(self, key, value):
        if value is None:
            raise ValueError(f"{key} cannot be None")
        return value


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(80), nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False, default=False)

    workout_exercises = db.relationship("WorkoutExercise", back_populates="exercise")
    workouts = db.relationship("Workout", secondary="workout_exercises", back_populates="exercises")


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Int(required=True)
    notes = fields.Str(allow_none=True)

class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(required=True, load_only=True)
    exercise_id = fields.Int(required=True, load_only=True)
    reps = fields.Int(allow_none=True)
    sets = fields.Int(allow_none=True)
    duration_seconds = fields.Int(allow_none=True)

    @marshmallow_validates('reps')
    def validate_reps(self, value):
        if value is not None and value < 0:
            raise ValidationError("Reps must be >= 0")
        return value
        
    @marshmallow_validates('sets')
    def validate_sets(self, value):
        if value is not None and value < 0:
            raise ValidationError("Sets must be >= 0")
        return value
    
    @post_load
    def check_metric_presence(self, data, **kwargs):
        reps = data.get('reps')
        sets = data.get('sets')
        dur = data.get('duration_seconds')
        if not ((reps and sets) or (dur and dur > 0)):
            raise ValidationError("Provide reps AND sets or diration_seconds > 0")
        return data
    

# nested schemas
class WorkoutExerciseWithExerciseSchema(WorkoutExerciseSchema):
    exercise = fields.Nested(ExerciseSchema, dump_only=True)

class WorkoutDetailsSchema(WorkoutSchema):
    workout_exercises = fields.List(fields.Nested(WorkoutExerciseWithExerciseSchema))

class ExerciseDetailsSchema(ExerciseSchema):
    workouts = fields.List(fields.Dict(), dump_only=True)
