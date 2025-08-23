Project Title: Workouts App
Project Description: This is the backend of a workout app that handles tracking of workouts, exercises, and the reps, sets, and duration of each exercise in a workout.

Installation: Run the following lines in the terminal:
    # install necessary dependencies 
    $ pipenv install
    $ pipenv shell

    # initialize and migrate database
    $ export FLASK_APP=app.app
    $ pipenv run flask db init
    $ pipenv run flask db migrate -m "initial migration"
    $ pipenv run flask db upgrade

    # Seed the database
    $ pipenv run python -m app.seed


Run Instructions:
    $ pipenv run flask run --port 5555
    visit http://localhost:5555

List with descriptions of all endpoints the API has:
    GET /workouts
        Lists all workouts

    GET /workouts/<id>
    Shows a single workout with its associated exercises

    POST /workouts
        Creates a workout

    DELETE /workouts/<id>
        Deletes a workout

    GET /exercises
        Lists all exercises

    GET /exercises/<id>
        Shows an exercise and associated workouts

    POST /exercises
        Creates an exercise

    DELETE /exercises/<id>
        Deletes an exercise

    POST workouts/<workout_id>/exercises/<exercise_id>/workout_exercises
        Adds an exercise to a workout, including reps/sets/duration