import pygame

from constants import Inputs
from entities.car import Car


class CarTrackEnv:
    def __init__(self, track, continuous=False):
        self.continuous = continuous
        self.track = track
        self.car = None
        self.dt = 1 / 60
        self.actions = (Inputs(i) for i in range(16))
        self._previous_progress = 0.0
        self._lap_progress = 0.0
        self._laps_completed = 0

    def reset(self):
        self.car = Car(self.track.start, self.track.tangent(self.track.start))
        nearest_point = self.track.nearest_point(self.car.pos)
        self._previous_progress = self.track.progress(nearest_point)
        self._lap_progress = 0.0
        self._laps_completed = 0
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
        reward_state = self.get_state(continuous=False)

        # Checks if within half track width radius circle from nearest point
        terminated = abs(reward_state[1]) > self.track.width / 2

        nearest_point = self.track.nearest_point(self.car.pos)
        progress = self.track.progress(nearest_point)
        progress_delta = progress - self._previous_progress

        # Progress around a closed track must wrap at the start of the track.
        if progress_delta < -0.5:
            progress_delta += 1.0

        self._lap_progress += max(progress_delta, 0)

        lap_completed = self._lap_progress >= 1.0
        if lap_completed:
            self._laps_completed += 1

        terminated = terminated or lap_completed
        reward = self.calc_reward(
            reward_state,
            terminated,
            progress_delta,
            lap_completed,
        )
        self._previous_progress = progress

        return next_state, reward, terminated

    def get_state(self, continuous=None):

        if continuous == None:
            continuous = self.continuous

        """
        Get current discretized for car
        Return:
            tuple:
                vel: Scalar car velocity
                trackline_distance: Signed distance between car and nearest trackline point
                angle_diff: Difference in angle between car's heading and the trackline tangent at the nearest point
                track_progress: Percent progress around track at nearest point
        """

        # Nearest trackline point to car
        nearest_point = self.track.nearest_point(self.car.pos)

        car_heading = pygame.Vector2(0.0, -1.0).rotate(self.car.angle)
        tangent = self.track.tangent(nearest_point)

        # Angle between car's heading and trackline tangent at nearest point
        angle_diff = tangent.angle_to(car_heading)
        angle_diff = (angle_diff + 180) % 360 - 180

        lateral_offset = self.car.pos - nearest_point
        normal = tangent.rotate(-90)
        signed_distance = lateral_offset.dot(normal)

        if continuous:
            return (
                self.car.vel,
                signed_distance,
                angle_diff,
                self.track.progress(nearest_point)
            )

        state = (
            20 * round(self.car.vel / 20),
            20 * round(signed_distance / 20),
            30 * round(angle_diff / 30),
            round(self.track.progress(nearest_point) * 10),
        )

        return state

    def calc_reward(
        self,
        state,
        terminated,
        progress_delta=0.0,
        lap_completed=False,
    ):
        """
        Calculates reward by measuring alignment and progress along track centerline
        Param:
            state:
            terminated:
            progress_delta: Change in car position in positive track direction
        Return:
            reward: Immediate reward for next state
        """

        vel, trackline_distance, angle_diff, progress = state

        if lap_completed:
            return 100
        if terminated:
            return -100

        distance_ratio = abs(trackline_distance) / (self.track.width / 2)
        alignment_ratio = abs(angle_diff) / 180
        return (
            50 * progress_delta
            - 0.05
            - distance_ratio * distance_ratio
            - 0.5 * alignment_ratio * alignment_ratio
        )
