# Flask SQLAlchemy Workout Application Backend

## Project Description

The **Flask SQLAlchemy Workout Application Backend** is a RESTful API built with Flask that allows personal trainers and fitness enthusiasts to manage workouts and exercises. The application supports creating, viewing, and deleting workouts and exercises, as well as assigning exercises to workouts with details such as sets, reps, and duration.

The project demonstrates the use of Flask, SQLAlchemy ORM, Marshmallow serialization, database migrations, model validations, schema validations, and RESTful API development.

---

## Features

* Create, view, and delete workouts.
* Create, view, and delete exercises.
* Assign exercises to workouts.
* Many-to-many relationship between workouts and exercises.
* Model validations.
* Schema validations using Marshmallow.
* Database constraints using SQLAlchemy.
* Database migrations using Flask-Migrate.
* Seed script for generating sample data.

---

## Technologies Used

* Python 3
* Flask
* Flask SQLAlchemy
* Flask RESTful
* Flask Migrate
* Marshmallow
* SQLite
* SQLAlchemy Serializer
* Git & GitHub

---

## Installation

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate into the project

```bash
cd Flask-SQL-Alchemy-Workout
```

### 3. Install dependencies

```bash
pipenv install
```

### 4. Activate the virtual environment

```bash
pipenv shell
```

---

## Database Setup

Initialize migrations (first time only):

```bash
python -m flask db init
```

Create a migration:

```bash
python -m flask db migrate -m "Initial migration"
```

Apply the migration:

```bash
python -m flask db upgrade
```

---

## Seed the Database

Populate the database with sample data:

```bash
python seed.py
```

---

## Running the Application

Start the development server:

```bash
python app.py
```

The application runs on:

```
http://127.0.0.1:5555
```

---

## API Endpoints

### Workouts

| Method | Endpoint         | Description                 |
| ------ | ---------------- | --------------------------- |
| GET    | `/workouts`      | Retrieve all workouts       |
| GET    | `/workouts/<id>` | Retrieve a specific workout |
| POST   | `/workouts`      | Create a workout            |
| DELETE | `/workouts/<id>` | Delete a workout            |

---

### Exercises

| Method | Endpoint          | Description                  |
| ------ | ----------------- | ---------------------------- |
| GET    | `/exercises`      | Retrieve all exercises       |
| GET    | `/exercises/<id>` | Retrieve a specific exercise |
| POST   | `/exercises`      | Create an exercise           |
| DELETE | `/exercises/<id>` | Delete an exercise           |

---

### Workout Exercises

| Method | Endpoint             | Description                  |
| ------ | -------------------- | ---------------------------- |
| POST   | `/workout-exercises` | Add an exercise to a workout |

---

## Data Validation

### Table Constraints

* Exercise names are unique.
* Sets must be greater than zero.
* Reps must be greater than zero.

### Model Validations

* Workout names cannot be empty.
* Exercise names must contain at least two characters.
* Sets and reps must be positive integers.

### Schema Validations

* Workout names require a minimum length.
* Exercise categories are restricted to:

  * Cardio
  * Strength
  * Flexibility
  * Balance
* Sets, reps, and duration must contain valid positive values.

---

## Project Structure

```
Flask-SQL-Alchemy-Workout/
│
├── app.py
├── config.py
├── models.py
├── schemas.py
├── seed.py
├── resources/
│   ├── workouts.py
│   ├── exercises.py
│   └── workout_exercises.py
├── migrations/
├── instance/
└── README.md
```

---

## Future Improvements

* Update (PUT/PATCH) endpoints.
* User authentication and authorization.
* Search and filtering.
* Workout history.
* Pagination.
* Automated unit testing.

---

## Author

**Duncan Munene**

Software Engineering Student

Moringa School
