from constants import Inputs
import random
import numpy as np

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import FeatureUnion
from sklearn.kernel_approximation import RBFSampler
from sklearn.linear_model import SGDRegressor

class Q_Approximation:

    def __init__(self, alpha, gamma, epsilon, env):
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon

        self.actions = (
            Inputs.FORWARD,
            Inputs.LEFT | Inputs.FORWARD,
            Inputs.RIGHT | Inputs.FORWARD
        )

        observation_examples = np.random.uniform(
            low=[0, -env.track.width / 2, -180, 0],
            high=[200, env.track.width / 2, 180, 1],
            size=(10000, 4)
        )

        self.scaler = StandardScaler()
        self.scaler.fit(observation_examples)

        self.featurizer = FeatureUnion([
            ("rbf1", RBFSampler(gamma=5.0, n_components=100)),
            ("rbf2", RBFSampler(gamma=2.0, n_components=100)),
            ("rbf3", RBFSampler(gamma=1.0, n_components=100)),
            ("rbf4", RBFSampler(gamma=0.5, n_components=100))
        ])

        self.featurizer.fit(
            self.scaler.transform(observation_examples)
        )

        self.models = {}

        initial_features = self.featurizer.transform(
            self.scaler.transform(observation_examples[:1])
        )

        for action in self.actions:
            model = SGDRegressor(
                learning_rate="constant",
                eta0=self.alpha,
                penalty=None
            )

            model.partial_fit(initial_features, [0.0])
            self.models[action] = model

    def featurize_state(self, state):

        scaled = self.scaler.transform([state])
        features = self.featurizer.transform(scaled)

        return features[0]

    def add(self, state, action):
        pass

    def predict(self, state, action=None):
        features = self.featurize_state(state)

        if action is None:
            return np.array([
                self.models[a].predict([features])[0]
                for a in self.actions
            ])

        return self.models[action].predict([features])[0]

    def update(self, state, action, reward, next_state, terminated):

        if(terminated == True):
            target = reward

        else:
            target = reward + self.gamma * max(
                self.predict(next_state)
            )

        features = self.featurize_state(state)

        self.models[action].partial_fit([features], [target])

    def choose_action(self, state):

        p = random.random()

        if p < self.epsilon:
            return random.choice(self.actions)
        
        q_values = self.predict(state)
        max_val = max(q_values)

        best_actions = []

        for action, q_value in zip(self.actions, q_values):
            if q_value == max_val:
                best_actions.append(action)

        return random.choice(best_actions)