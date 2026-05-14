class WorkoutStatistics:
    def __init__(self):
        self.workouts = []

    def add_workout(self, date, exercise, sets, reps, weight):
        self.workouts.append({
            'date': date,
            'exercise': exercise,
            'sets': sets,
            'reps': reps,
            'weight': weight
        })

    def get_workout_by_date(self, date):
        return [workout for workout in self.workouts if workout['date'] == date]

    def get_workout_by_exercise(self, exercise):
        return [workout for workout in self.workouts if workout['exercise'] == exercise]

    def get_total_sets(self):
        return sum(workout['sets'] for workout in self.workouts)

    def get_total_reps(self):
        return sum(workout['reps'] for workout in self.workouts)

    def get_total_weight(self):
        return sum(workout['weight'] for workout in self.workouts)

    def print_workouts(self):
        for workout in self.workouts:
            print(f"Date: {workout['date']}, Exercise: {workout['exercise']}, Sets: {workout['sets']}, Reps: {workout['reps']}, Weight: {workout['weight']}")

class Exercise:
    def __init__(self, name, muscle_group):
        self.name = name
        self.muscle_group = muscle_group

    def __str__(self):
        return f"{self.name} ({self.muscle_group})"

class MuscleGroup:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name

workout_stats = WorkoutStatistics()
workout_stats.add_workout('2024-01-01', 'Bench Press', 3, 8, 100)
workout_stats.add_workout('2024-01-02', 'Squats', 4, 10, 120)
workout_stats.add_workout('2024-01-03', 'Deadlifts', 3, 8, 150)

muscle_group = MuscleGroup('Chest')
exercise = Exercise('Bench Press', muscle_group)

workout_stats.print_workouts()
print(f"Total Sets: {workout_stats.get_total_sets()}")
print(f"Total Reps: {workout_stats.get_total_reps()}")
print(f"Total Weight: {workout_stats.get_total_weight()}")
print(f"Workouts by Date: {workout_stats.get_workout_by_date('2024-01-01')}")
print(f"Workouts by Exercise: {workout_stats.get_workout_by_exercise('Bench Press')}")
print(f"Exercise: {exercise}")
print(f"Muscle Group: {muscle_group}")