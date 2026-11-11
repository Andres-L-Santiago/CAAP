import pygame

from constants import Inputs
from entities.car import Car


class CarTrackEnv:
    def __init__(self, track):
        self.track = track
        self.car = None
        self.dt = 1 / 60
        self.actions = (Inputs(i) for i in range(16))

    def reset(self):
        self.car = Car(self.track.start, self.track.tangent(self.track.start))
        return self.get_state()

    def step(self, action):
        """
        Take one step in the environment
        Param:
            action:
        Return:
            next_state: The next state
            reward: Immediate reward
            done: Is next_state terminal
        """

        self.car.update(self.dt, action)

        next_state = self.get_state()

        # Checks if within half track width radius circle from nearest point
        terminated = next_state[1] > self.track.width / 2

        reward = self.calc_reward(next_state, terminated)

        return next_state, reward, terminated

    def get_state(self):
        """
        Get current discretized for car
        Return:
            tuple:
                vel: Scalar car velocity
                trackline_distance: Distance between car and nearest trackline point
                angle_diff: Difference in angle between car's heading and the trackline tangent at the nearest point
        """

        # Nearest trackline point to car
        nearest_point = self.track.nearest_point(self.car.pos)

        car_heading = pygame.Vector2(0.0, -1.0).rotate(self.car.angle)
        tangent = self.track.tangent(nearest_point)

        # Angle between car's heading and trackline tangent at nearest point
        angle_diff = tangent.angle_to(car_heading)

        state = (
            10 * round(self.car.vel / 10),
            10 * round(self.car.pos.distance_to(nearest_point) / 10),
            10 * round(angle_diff / 10),
        )

        return state

    def calc_reward(self, state, terminated):
        """
        Calculates reward by measuring percent progress around track and whether car is still on track
        Param:
            state:
            terminated:
        Return:
            reward: Immediate reward for next state
        """

        vel, trackline_distance, angle_diff = state

        nearest_point = self.track.nearest_point(self.car.pos)

        return -100 if terminated else 100 * self.track.progress(nearest_point)
