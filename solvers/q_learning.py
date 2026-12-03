import pickle
import random

from constants import Inputs


class QLearning:
    def __init__(self, alpha, gamma, epsilon):
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon

        self.actions = (
            Inputs.FORWARD,
            Inputs.LEFT | Inputs.FORWARD,
            Inputs.RIGHT | Inputs.FORWARD,
        )

        self.q_table = {}

    def save(self, path):
        with open(path, "wb") as model_file:
            pickle.dump(
                {"model": "tabular", "q_table": self.q_table},
                model_file,
            )

    def load(self, path):
        with open(path, "rb") as model_file:
            saved_model = pickle.load(model_file)

        if (
            not isinstance(saved_model, dict)
            or saved_model.get("model") != "tabular"
            or not isinstance(saved_model.get("q_table"), dict)
        ):
            raise ValueError(f"{path} does not contain a tabular Q model")

        self.q_table = saved_model["q_table"]

    def add(self, state, action):

        if (state, action) not in self.q_table:
            self.q_table[(state, action)] = 0.0

    def update(self, state, action, reward, next_state, terminated):

        if terminated:
            max_val = 0

        else:
            next_values = [
                self.q_table[(next_state, next_action)]
                for next_action in self.actions
                if (next_state, next_action) in self.q_table
            ]
            max_val = max(next_values, default=0.0)

        self.q_table[(state, action)] = self.q_table[(state, action)] + self.alpha * (
            reward + self.gamma * max_val - self.q_table[(state, action)]
        )

    def choose_action(self, state):

        p = random.random()

        if p < self.epsilon:
            return random.choice(self.actions)

        known_actions = [
            action for action in self.actions if (state, action) in self.q_table
        ]
        if not known_actions:
            return random.choice(self.actions)

        max_val = max(self.q_table[(state, action)] for action in known_actions)
        best_actions = [
            action
            for action in known_actions
            if self.q_table[(state, action)] == max_val
        ]
        return random.choice(best_actions)
