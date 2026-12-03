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

        if terminated == True:
            max_val = 0

        else:
            max_val = float("-inf")

            for next_action in self.actions:
                q_value = self.q_table.get((next_state, next_action), 0.0)

                if q_value > max_val:
                    max_val = q_value

        self.q_table[(state, action)] = self.q_table[(state, action)] + self.alpha * (
            reward + self.gamma * max_val - self.q_table[(state, action)]
        )

    def choose_action(self, state):

        p = random.random()

        if p < self.epsilon:
            return random.choice(self.actions)

        else:
            max_val = float("-inf")

            for action in self.actions:
                q_value = self.q_table.get((state, action), 0.0)

                if q_value > max_val:
                    max_val = q_value

            best_actions = []

            for action in self.actions:
                q_value = self.q_table.get((state, action), 0.0)

                if q_value == max_val:
                    best_actions.append(action)

            return random.choice(best_actions)
