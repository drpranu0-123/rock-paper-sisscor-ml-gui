# ml_model.py
import os
import random
import joblib
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

moves = ['rock', 'paper', 'scissors']
move_to_num = {'rock': 0, 'paper': 1, 'scissors': 2}
num_to_move = {0: 'rock', 1: 'paper', 2: 'scissors'}

model_filename = 'rps_model.pkl'

class RPSModel:
    def __init__(self):
        self.history = []
        self.trained = False
        self.model = DecisionTreeClassifier()

        if os.path.exists(model_filename):
            self.model = joblib.load(model_filename)
            self.trained = True

    def update_model(self):
        if len(self.history) >= 3:
            df = pd.DataFrame(self.history, columns=['prev1', 'prev2', 'prev3', 'target'])
            X = df[['prev1', 'prev2', 'prev3']]
            y = df['target']
            self.model.fit(X, y)
            self.trained = True

    def predict_move(self):
        if len(self.history) >= 3:
            last_moves = [move_to_num[m] for m in [self.history[-3][3], self.history[-2][3], self.history[-1][3]]]
            prediction = self.model.predict([last_moves])[0]
            predicted_move = num_to_move[prediction]
            # Counter predicted move
            return {
                'rock': 'paper',
                'paper': 'scissors',
                'scissors': 'rock'
            }[predicted_move]
        else:
            return random.choice(moves)

    def add_to_history(self, player_move):
        if len(self.history) >= 3:
            prev_moves = [move_to_num[m] for m in [self.history[-3][3], self.history[-2][3], self.history[-1][3]]]
            self.history.append(prev_moves + [move_to_num[player_move]])
        else:
            self.history.append([random.randint(0, 2) for _ in range(3)] + [move_to_num[player_move]])

    def save_model(self):
        if self.trained:
            joblib.dump(self.model, model_filename)
